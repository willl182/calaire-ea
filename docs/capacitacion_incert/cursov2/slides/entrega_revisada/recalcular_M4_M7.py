from pathlib import Path
import csv,math,statistics,json
base=Path(__file__).resolve().parents[2]
def fit(x,y):
 mx=statistics.mean(x);my=statistics.mean(y)
 m=sum((a-mx)*(b-my) for a,b in zip(x,y))/sum((a-mx)**2 for a in x);b=my-m*mx
 e=[v-b-m*u for u,v in zip(x,y)]
 return dict(pendiente=m,intercepto=b,s_residual=math.sqrt(sum(v*v for v in e)/(len(x)-2)),max_residuo=max(map(abs,e)))
m4=[.25,1/math.sqrt(3),1.2/math.sqrt(3),2/math.sqrt(3),.36/math.sqrt(3),.05/math.sqrt(3),1.8/2];v=sum(x*x for x in m4)
report={'M4':dict(componentes=m4,varianza=v,uc=math.sqrt(v),U=2*math.sqrt(v),W=100*2*math.sqrt(v)/120,porcentajes=[100*x*x/v for x in m4])}
rows=list(csv.DictReader((base/'datasets/dataset_verificacion_multipunto.csv').open()));fits=[];out=[]
for j in ['1','2','3']:
 d=[r for r in rows if r['ciclo']==j];x=[(float(r['lectura_ref'])+.4)/1.003 for r in d];y=[float(r['lectura_uut']) for r in d]
 f=fit(x,y);f['ciclo']=j;fits.append(f)
 for r,a,b in zip(d,x,y):out.append(dict(ciclo=j,punto=r['punto'],nominal=r['nivel_nominal'],X=a,d=b-a,cumple=abs(b-a)<=1.5 if a<=50 else abs(100*(b-a)/a)<=3.1))
report['M5']=dict(ajustes=fits,sd_pendientes=statistics.stdev(f['pendiente'] for f in fits),sd_interceptos=statistics.stdev(f['intercepto'] for f in fits),filas=out)
rows=list(csv.DictReader((base/'datasets/dataset_nox_gpt_convertidor.csv').open()));fits=[]
for j in ['1','2','3']:
 d=[r for r in rows if r['ciclo']==j and r['nivel']!='cero'];f=fit([float(r['no2_gpt_nmol_mol']) for r in d],[float(r['lectura_no2_nmol_mol']) for r in d]);f['ciclo']=j;fits.append(f)
redisenado=fit([0,40,80,120,160],[.75,39.02,77.65,116.62,155.95])
eta=.97;diff=5;channels=(1.2**2+1)/eta**2;ve=(diff/eta**2*.01)**2
report['M6']=dict(ajustes_GPT_historicos=fits,ejemplo_E04_redisenado=redisenado,y=diff/eta,uc_rho0=math.sqrt(channels+ve),uc_rho07=math.sqrt((1.2**2+1-2*.7*1.2)/eta**2+ve),anexo_suma_varianzas_listadas=sum([0,.81,0,.07,.19,0,.06,.12,7.30,10.4,.33,2.08,1.08,4.33,4.33,.36]))
x=100;a0=.41;a1=.9971;ux=math.sqrt(.28**2+(.00292*x)**2);v=a1*a1*ux*ux+.28**2+(x*.0046)**2+2*x*(-3.47e-4)
report['M7']=dict(ux=ux,y=a0+a1*x,varianza=v,uc=math.sqrt(v),U=2*math.sqrt(v),reporte_dos_cifras='(100.1 ± 1.2) nmol/mol')
p=base/'slides/entrega_revisada/recalculo_M4_M7.json';p.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
for k,v in report.items():print(k,{a:b for a,b in v.items() if a!='filas'})
