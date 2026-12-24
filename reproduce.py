import csv,json,itertools
from pathlib import Path
p=Path(__file__).resolve().parent / 'data'; p.mkdir(exist_ok=True); o=p
sources=[
['Q1','千瓜数据 小红书护肤品牌种草周榜（链接日期2026-08-30）','https://wap.qian-gua.com/rank/branddata/49/7/20260830/84.html','公开搜索索引快照；展示更新2026-08-31；非官方全量；互动以万为单位四舍五入'],
['Q2','千瓜数据 小红书护肤商业投放周榜（链接日期2026-08-30）','https://qian-gua.com/rank/brand/92/7/20260830/84.html','公开搜索索引快照；预估费用不是实际花费；薇诺娜商业数据未核'],
['G1','国元证券 2025-11-18 商社美护行业周报 表2/3','https://pdf.dfcfw.com/pdf/H3_AP202511191784107163_1.pdf','天猫大美妆和抖音电商营销观察原榜转引；成交名次非GMV份额；欧莱雅按原榜品牌名归并']]
data=[
['巴黎欧莱雅',4477,1055700,741500,221600,92600,373,334200,2143100,363],
['雅诗兰黛',2811,553300,400300,121700,31300,288,332500,2879900,280],
['珀莱雅',2020,495500,396000,76000,23400,240,343600,1656100,238],
['兰蔻',3807,472000,327100,105900,39000,175,290700,3165900,172],
['薇诺娜',1315,322200,255500,49000,17700,None,None,None,None]]
rank=[
['珀莱雅',1,1,1,2],['巴黎欧莱雅',2,4,3,3],['雅诗兰黛',4,2,7,8],['兰蔻',3,3,None,10],['薇诺娜',9,8,9,None]]
notes=sum(r[1] for r in data);eng=sum(r[2] for r in data);n4=sum(r[1] for r in data[:4]); e4=sum(r[2] for r in data[:4])
cn=sum(r[6] for r in data[:4]);ce=sum(r[7] for r in data[:4])
result=[]
for b,n,e,l,s,c,a,ae,cost,k in data:
 result.append(dict(brand=b,notes=n,interactions=e,likes=l,saves=s,comments=c,sov=n/notes,interaction_share=e/eng,avg=e/n,save_share=s/e,notes_sov_4=n/n4 if a else None,interaction_share_4=e/e4 if a else None,commercial_notes=a,commercial_interactions=ae,estimated_spend=cost,creators=k,commercial_sov=a/cn if a else None,commercial_interaction_share=ae/ce if a else None,commercial_avg=ae/a if a else None,estimated_cpe=cost/ae if a else None,quality_gap=e-l-s-c,source='Q1;Q2' if a else 'Q1'))
def write(name,head,rows):
 with (p/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(head);w.writerows(rows)
write('xhs_brand_metrics.csv',list(result[0]),[r.values() for r in result])
write('sales_rank.csv',['brand','tmall_2024','tmall_2025','douyin_2024','douyin_2025','source_id'],[r+['G1'] for r in rank])
write('sources.csv',['source_id','name','url','limitation'],sources)
collect=[[platform,b,phase,day,'','','','','','','','','','待采集'] for platform,b,phase in itertools.product(['小红书','抖音','微博'],[r[0] for r in data],['预热期','爆发期','长尾期']) for day in ['']]
write('post_collection_template.csv',['platform','brand','phase','publish_date','post_id','url','content_type','account_type','paid_flag','likes','comments','saves','shares','status'],collect)
(p/'data.json').write_text(json.dumps(dict(raw=data,metrics=result,rank=rank,sources=sources,collect=collect),ensure_ascii=False),encoding='utf8')
assert len(data)==5 and len(rank)==5
assert abs(sum(r['sov'] for r in result)-1)<1e-10
assert abs(sum(r['interaction_share'] for r in result)-1)<1e-10
for r in result: assert abs(r['quality_gap'])<=200
print(notes,eng,cn,ce); print([(r['brand'],round(100*r['sov'],1),round(100*r['interaction_share'],1),round(r['avg'],1),r['estimated_cpe']) for r in result])
