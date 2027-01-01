"""Ghép app quản lý: lấy phần vẽ mẫu, kho, đơn từ web khách (../../index.html) để hai bên luôn giống nhau.
Chạy lại mỗi khi sửa web khách hoặc sửa file trong thư mục nguon:  python3 quan-ly/nguon/tao.py"""
import pathlib,re
d=pathlib.Path(__file__).resolve().parent; L=(d/'../../index.html').read_text().split('\n')
at=lambda s:next(i for i,x in enumerate(L) if x.startswith(s))
e=L[at('const $=i=>'):at('const disc=')+1]
for s in ['let fT;const fontsOf=','const line=','function sum(','const PV=','const zone=','const GR=','const shipFee=','const ST=','const now=','const key=','const SKU=','let KHO=','const held=','const say=','function move(','function lowCheck(','const byId=','function expire(','function pay(','function pack(','const pic=','const norm=','const smp=','const idb=']: e.append(L[at(s)])
e+=L[at('function qr('):at('const toast=')]+L[at('function printCanvas('):at('async function png300(')]
p=L[at('async function png300(')]; assert p.count('11811')==2
e.append(p.replace('png300(cv)','png300(cv,ppm)').replace('11811','ppm'))
root=next(x for x in L if x.startswith(':root{')); th=L[at(':root[data-theme')]
font=re.search(r'<link rel="stylesheet"[^>]+>',L[at('<link rel="stylesheet"')])[0]
R=lambda n:(d/n).read_text()
(d/'../index.html').write_text(f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><!-- File này do nguon/tao.py ghép ra, đừng sửa trực tiếp -->
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Xưởng in, quản lý</title><meta name="robots" content="noindex"><meta name="theme-color" content="#ffd91a">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Xưởng in"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
{font}
<style>
{root}
{th}
{R('app.css')}</style></head><body>
{R('than.html')}<script>
{{
{chr(10).join(e)}
{R('app.js')}}}
</script></body></html>
''')
print('xong')
