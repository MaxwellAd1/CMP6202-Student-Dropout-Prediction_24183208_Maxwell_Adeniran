from pathlib import Path
import hashlib,json,re,math
import numpy as np,pandas as pd,nbformat
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix,accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,average_precision_score
from docx import Document

r=Path(__file__).resolve().parents[1]
manifest=json.loads((r/'results/frozen_manifest.json').read_text())
ledger=json.loads((r/'results/test_evaluation_ledger.json').read_text())
# Notebook hashes the canonical UTF-8 text before Windows newline translation.
assert hashlib.sha256((r/'results/frozen_manifest.json').read_text(encoding='utf-8').encode('utf-8')).hexdigest()==ledger['manifest_sha256']
assert hashlib.sha256((r/'results/test_predictions.csv').read_bytes()).hexdigest()==ledger['prediction_sha256']
assert ledger['test_prediction_batches']==1
raw=pd.read_csv(r/'data/dataset.csv')
assert hashlib.sha256((r/'data/dataset.csv').read_bytes()).hexdigest()==manifest['dataset_sha256']
b=raw[raw.Target.isin(['Graduate','Dropout'])].copy();y=b.Target.map({'Graduate':0,'Dropout':1})
train_rows,test_rows=train_test_split(b.index,test_size=.2,random_state=42,stratify=y)
assert train_rows.tolist()==manifest['train_rows'] and test_rows.tolist()==manifest['test_rows']
assert len(train_rows)==2904 and len(test_rows)==726
assert set(train_rows).isdisjoint(test_rows)
pred=pd.read_csv(r/'results/test_predictions.csv')
metrics=pd.read_csv(r/'results/test_metrics.csv')
reports=json.loads((r/'results/classification_reports.json').read_text())
for (a,m),g in pred.groupby(['Experiment','Model']):
 assert g.source_row.tolist()==test_rows.tolist()
 assert g.actual.tolist()==y.loc[test_rows].tolist()
 assert g.probability.between(0,1).all() and g.predicted.isin([0,1]).all()
 row=metrics[(metrics.Experiment==a)&(metrics.Model==m)].iloc[0]
 cm=confusion_matrix(g.actual,g.predicted,labels=[0,1]).ravel()
 assert cm.tolist()==row[['TN','FP','FN','TP']].tolist()
 for label,fn,args in [('Accuracy',accuracy_score,()),('Precision',precision_score,()),('Recall',recall_score,()),('F1',f1_score,())]:
  kwargs={'zero_division':0} if label in ['Precision','Recall','F1'] else {}
  assert math.isclose(fn(g.actual,g.predicted,**kwargs),row[label],abs_tol=1e-12)
 assert math.isclose(roc_auc_score(g.actual,g.probability),row['ROC-AUC'],abs_tol=1e-12)
 assert math.isclose(average_precision_score(g.actual,g.probability),row['Average precision'],abs_tol=1e-12)
 assert reports[a+' / '+m]['Dropout']['support']==284
 assert reports[a+' / '+m]['Graduate']['support']==442
nb=nbformat.read(r/'CMP6202_Student_Dropout_Prediction_Completed.ipynb',as_version=4)
nbformat.validate(nb)
code=[c for c in nb.cells if c.cell_type=='code']
assert all(c.execution_count is not None for c in code)
assert not any(o.output_type=='error' for c in code for o in c.outputs)
assert any('Reusing recorded predictions' in o.get('text','') for c in code for o in c.outputs)
assert manifest['primary']==['First semester','Logistic Regression']
doc=Document(r/'CMP6202_Report_Draft.docx')
all_text='\n'.join(p.text for p in doc.paragraphs)+'\n'+'\n'.join(c.text for t in doc.tables for row in t.rows for c in row.cells)
for value in ['0.8027','238/284','46','71','0.8194','0.8259']:assert value in all_text,value
assert 'STUDENT TO COMPLETE' in all_text
for p in doc.paragraphs:
 for run in p.runs:assert str(run.font.color.rgb) not in ['FF0000','EE0000']
assert (r/'originals/CMP6202_Student_Dropout_Prediction (7).ipynb').stat().st_size==1141728
result={'status':'passed','code_cells_executed':len(code),'notebook_schema_valid':True,'cached_test_reused_on_verification_run':True,'test_prediction_batches':1,'metrics_independently_recomputed_from_cache':True,'original_split_recreated_and_matched':True,'report_key_values_checked':True,'student_placeholders_intentionally_retained':True}
(r/'results/delivery_checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
