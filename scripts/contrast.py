def L(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    a,b=L(a),L(b); return (max(a,b)+0.05)/(min(a,b)+0.05)
pairs={'light':[('#1A1F24','#F5F0E6','ink/surface'),('#5E5866','#F5F0E6','muted/surface'),('#5E5866','#FBF8F2','muted/raised'),('#7A5F32','#F5F0E6','brass-text/surface'),('#9C7F4E','#F5F0E6','brass/surface'),('#F5F0E6','#23192D','on-aub/aub'),('#F5F0E6','#3C3246','on-aub/plum'),('#C2A46F','#23192D','brassdark/aub'),('#2F3B33','#F5F0E6','green/surface')],
'dark':[('#F2ECE1','#15191D','ink/surface'),('#A9A2AE','#15191D','muted/surface'),('#A9A2AE','#1F242A','muted/raised'),('#C2A46F','#15191D','brass/surface'),('#F5F0E6','#4A3A5C','on-aub/aub'),('#F5F0E6','#6B5A7E','on-aub/plum'),('#8FA595','#15191D','green/surface'),('#4A3A5C','#15191D','aub block/ground'),('#23192D','#15191D','aub orig/ground')]}
for t,ps in pairs.items():
    for a,b,n in ps: print(t,n,round(cr(a,b),2))
