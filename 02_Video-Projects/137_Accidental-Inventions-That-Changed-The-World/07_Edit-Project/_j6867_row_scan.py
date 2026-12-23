0import json,re,sys
0fl=json.load(open(sys.argv[1]))
0NAMES=r'Greatbatch|Bénédictus|Édouard|Fry|Goodyear|Fleming|Silver|Wilson|Chardack|Gage|Florey|Heatley|Spencer|William|Andrew|Rune|Elmqvist|Åke|Senning|Charles|Alexander|Howard|Ernst|Chain|Norman'
0HAND=r'\b(pick(s|ed|ing)? up|lift(s|ed|ing)?|turn(s|ing)? (it |them )?over|hand(s|ing)? (it |them )?over|pass(es|ing)?|tear(s|ing)?|torn|peel(s|ing|ed)?|pour(s|ing|ed)?|stretch(es|ing)?|grab(s|bing)?|pull(s|ing)?|push(es|ing)?|place(s|d)?|set(s)? (it |them )?(down|onto|on)|slid(e|es|ing)|knead(s|ing)?|stir(s|ring)?|mix(es|ing)?|sprinkl(e|es|ing)|wip(e|es|ing)|unwrap(s|ping)?|reach(es|ing)?|lower(s|ing)?|rais(e|es|ing)|fold(s|ing)?|dip(s|ping)?|scrap(e|es|ing)|rub(s|bing)?|tie(s)?|tying|drop(s|ping)?|carr(y|ies|ying)|toss(es|ing)?|insert(s|ing)?|press(es|ing)?|smear(s|ing)?|spread(s|ing)?|cut(s|ting)?|stick(s|ing)?|apply|applies|squeez(e|es|ing)|shak(e|es|ing)|open(s|ing)?|clos(e|es|ing))\b'
0out=[]
0for r in fl:
0    p=r['prompt']; core=p.split(' Continuity:')[0]
0    f=[]
0    n=sorted(set(re.findall(NAMES,p)))
0    if n: f.append('NAME:'+'/'.join(n))
0    h=sorted(set(m.group(0).lower() for m in re.finditer(HAND,core,re.I)))
0    if h: f.append('HANDLED:'+'/'.join(h))
0    if re.search(r'resistor|colour[- ]band|color[- ]band',p,re.I): f.append('RESISTOR')
0    if re.search(r'\bdial|meter\b|gauge|clock|\bscale\b|thermometer',p,re.I): f.append('DIAL')
0    cont=p.split('Continuity:')[1].split('Camera:')[0] if 'Continuity:' in p else ''
0    if re.search(r'\bSame\b|\bas P\d|\bas S\d',cont) or not re.search(r'\b1[5-9]\d\d\b|\b20[0-2]\d\b',p): f.append('YEAR/PLACE_NOT_SELF_CONTAINED')
0    out.append({'id':r['id'],'model':r['source_kind'],'hold_s':r['hold_s'],'explorer':r['explorer'],'flags':f,'spoken':r['spoken'],'continuity_set':r['continuity_set'],'camera_move':r['camera_move'],'prompt_v04':p})
0json.dump(out,open(sys.argv[2],'w'),indent=1,ensure_ascii=False)
0from collections import Counter
0c=Counter(x.split(':')[0] for o in out for x in o['flags'])
0print(len(out),'rows;',sum(1 for o in out if o['flags']),'flagged;',dict(c))
