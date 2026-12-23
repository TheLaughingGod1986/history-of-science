import json,sys,math
sys.path.insert(0,'.'); from rows import R
scan={o['id']:o for o in json.load(open('scan.json'))}
TAIL_E=" One continuous shot. Stable warm light, zero flicker. Hands and props stay exactly where they are; nothing is picked up, turned over, handed over, torn, peeled or poured. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Orbit."
rows={}; clips=0; moved=[]
for i,o in scan.items():
    v=R[i]
    if v[0] in ('GRAPHIC','ARCHIVE'):
        rows[i]={"source_kind":"code_graphic" if v[0]=='GRAPHIC' else "archive_parallax","note":v[1],"why":v[2],"was":o['model']}
        moved.append(i); continue
    scene,motion,cam,why=v
    mot=f" The only motion in the scene: {motion}." if motion else " Nothing in the scene moves; only the camera moves."
    exp="" if o['explorer'] else " No Explorer."
    p=f"Premium 3D cartoon in the HOS warm period palette. {scene}.{mot} Camera: {cam}.{TAIL_E}{exp}"
    rows[i]={"prompt":p,"why":why,"model":o['model'],"hold_s":o['hold_s']}
    clips+=1
retries=math.ceil(clips/4)
out={"film":"137","for":"PICTURE_PLAN_v04.json, parts/part-01..05_plates_v04.json and 10_Shorts/S01..S02_plates_v04.json",
 "rule":"Where a row is listed here, this wins over the plates. Every Flow row is listed.",
 "at":"2026-12-23","by":"claudecode (worker draft J6867, for the Chief)",
 "ruling":"J6620 test: one slow camera move and at most one small motion; nobody picks up, turns over, hands over, tears, peels or pours anything; if the still shows the action it stays still; no real names; resistor values only in our graphics; no dial faces with marks; every prompt names its year and place.",
 "count":{"flow_rows_v04":len(scan),"moved_to_our_graphic":len([m for m in moved if rows[m]['source_kind']=='code_graphic']),"moved_to_archive":len([m for m in moved if rows[m]['source_kind']=='archive_parallax']),"clips_left":clips,"credits_first_try":clips*5,"retries_one_in_four":retries,"credits_retries":retries*5,"credits_total":clips*5+retries*5,"credit_basis":"5 credits a clip (Veo 3.1 Lite 8 s); Omni rows priced the same here by the brief","gbp":0,"generated":0},
 "moved":moved,"rows":rows}
json.dump(out,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
print(json.dumps(out['count']))
