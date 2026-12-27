"""Use perturbed public coordinates for block validation. Report aggregate metrics only. Place Grid_250m_As_JG_predictor2.csv from Nath (2022), DOI 10.4211/hs.d4f4b7601c694667bdf62a7826cad1a6, beside this script."""
from pathlib import Path
import hashlib,csv,collections,statistics
import pandas as pd
import numpy as np
from pyproj import Transformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, StratifiedGroupKFold,train_test_split
from sklearn.metrics import roc_auc_score,confusion_matrix
folder=Path(__file__).resolve().parent
raw=folder/'Grid_250m_As_JG_predictor2.csv'
assert hashlib.md5(raw.read_bytes()).hexdigest()=='32804f157c968c095fdd7098b60d6fe5'
data=pd.read_csv(raw);X=data.drop(columns=['As_class','latitude','longitude']);y=data.As_class.astype(int);n=len(data)
assert X.shape==(2392,18) and set(y)=={0,1} and X.notna().all(axis=None)
xx,yy=Transformer.from_crs('EPSG:4326','EPSG:32646',always_xy=True).transform(data.longitude.values,data.latitude.values)
assert np.isfinite(xx).all() and np.isfinite(yy).all()
def group(size):
 a,b=np.floor(xx/size).astype(int),np.floor(yy/size).astype(int)
 return [f'{u}:{v}' for u,v in zip(a,b)]
plan=[]
initial,test=train_test_split(np.arange(n),test_size=.20,stratify=y,random_state=17)
plan.append(('Single random 80/20',0,0,initial,test))
for k,(tr,te) in enumerate(StratifiedKFold(5,shuffle=True,random_state=17).split(X,y),1):
 plan.append(('Five random holdouts',k,0,tr,te))
for size in [10000,20000]:
 g=np.asarray(group(size));split=StratifiedGroupKFold(5,shuffle=True,random_state=17)
 for k,(tr,te) in enumerate(split.split(X,y,groups=g),1):
  assert not(set(g[tr])&set(g[te]))
  plan.append((f'{size//1000} km grouped holdout',k,len(set(g[te])),tr,te))
scores=[]
for name,k,regions,tr,te in plan:
 assert len(set(y.iloc[te]))==2
 model=RandomForestClassifier(n_estimators=1000,max_features=5,random_state=17,n_jobs=5)
 prob=model.fit(X.iloc[tr],y.iloc[tr]).predict_proba(X.iloc[te])[:,1]
 tn,fp,fn,tp=confusion_matrix(y.iloc[te],prob>=.51,labels=[0,1]).ravel()
 auc=roc_auc_score(y.iloc[te],prob)
 scores.append([name,k,regions,len(tr),len(te),int(y.iloc[te].sum()),tn,fp,fn,tp,round(auc,6),round((tp+tn)/len(te),6),round(tp/(tp+fn),6),round(tn/(tn+fp),6)])
with (folder/'recomputed_metrics.csv').open('w',encoding='utf-8-sig',newline='') as f:
 cw=csv.writer(f);cw.writerow(['Validation','Fold','Test blocks','Training cells','Test cells','Observed high cells','TN','FP','FN','TP','AUC','Accuracy','Sensitivity','Specificity']);cw.writerows(scores)
print('Class counts',dict(collections.Counter(y)),'Distinct blocks',len(set(group(10000))),len(set(group(20000))),flush=True)
for name in dict.fromkeys(r[0] for r in scores):
 sub=[row for row in scores if row[0]==name]
 print(name,[r[4] for r in sub],statistics.mean(r[10] for r in sub),min(r[10] for r in sub),max(r[10] for r in sub),flush=True)

