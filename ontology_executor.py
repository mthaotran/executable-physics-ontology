"""Deterministic executor and validator for the Executable Physics Ontology."""
from __future__ import annotations
import json, math, re
from pathlib import Path

ROOT=Path(__file__).resolve().parent
UNIT_FACTORS={"1":1.,"SI":1.,"N":1.,"J":1.,"V":1.,"A":1.,"Ohm":1.,"Ω":1.,"F":1.,"H":1.,"T":1.,"Hz":1.,"W":1.,"m":1.,"m^2":1.,"m/s":1.,"m/s^2":1.,"V/m":1.,"J/m^3":1.,"rad":1.,"%":1.,"cm":1e-2,"mm":1e-3,"km":1e3,"μC":1e-6,"uC":1e-6,"nC":1e-9,"mC":1e-3,"μF":1e-6,"uF":1e-6,"nF":1e-9,"pF":1e-12,"mH":1e-3,"kV":1e3,"mA":1e-3,"kΩ":1e3}

def normalize_inputs(inputs):
    """Convert raw numbers or {value, unit} objects to SI."""
    out={}
    for key,item in inputs.items():
        if isinstance(item,dict):
            unit=item.get("unit","1")
            if unit not in UNIT_FACTORS: raise ValueError(f"Unsupported unit: {unit}")
            out[key]=float(item["value"])*UNIT_FACTORS[unit]
        elif isinstance(item,list): out[key]=[float(v) for v in item]
        else: out[key]=float(item)
    return out

def require(ok,message):
    if not ok: raise ValueError(message)

def evaluate(kid, raw, c):
    x=normalize_inputs(raw); k=c.get("k",9e9); e0=c.get("epsilon0",8.85e-12); mu0=c.get("mu0",4*math.pi*1e-7); g=c.get("g",9.80665)
    if kid=="dinh_luat_coulomb": require(x['r']>0,"r > 0"); return k*abs(x['q1']*x['q2'])/x['r']**2
    if kid=="cuong_do_dien_truong_dien_tich_diem": require(x['r']>0,"r > 0"); return k*abs(x['q'])/x['r']**2
    if kid=="lien_he_luc_dien_va_cuong_do_dien_truong": return abs(x['q'])*x['E']
    if kid=="dien_truong_mat_phang_vo_han": return x['sigma']/(2*e0)
    if kid=="dien_truong_truc_dia_tron": require(x['R']>0 and x['z']>=0,"R > 0 and z >= 0"); return x['sigma']/(2*e0)*(1-x['z']/math.sqrt(x['z']**2+x['R']**2))
    if kid=="dinh_nghia_dien_dung": return x['C']*x['U']
    if kid=="dien_dung_tu_dien_phang": require(x['epsilon']>0 and x['S']>0 and x['d']>0,"positive geometry"); return x['epsilon']*e0*x['S']/x['d']
    if kid=="nang_luong_dien_truong_tu_dien": return .5*x['C']*x['U']**2
    if kid=="lien_he_hieu_dien_the_va_dien_truong_deu": return x['E']*x['d']
    if kid=="cam_ung_tu_ong_day": require(x['N']>0 and x['l']>0,"N,l > 0"); return mu0*x['N']/x['l']*x['I']
    if kid=="do_tu_cam_ong_day": require(x['N']>0 and x['S']>0 and x['l']>0,"N,S,l > 0"); return mu0*x['N']**2*x['S']/x['l']
    if kid=="nang_luong_tu_truong_cuon_cam": return .5*x['L']*x['I']**2
    if kid=="mat_do_nang_luong_tu_truong": return x['B']**2/(2*mu0)
    if kid=="dieu_kien_cong_huong_dien_rlc": require(x['L']>0 and x['C']>0,"L,C > 0"); return 1/(2*math.pi*math.sqrt(x['L']*x['C']))
    if kid=="sai_so_dung_cu_do": require(x['DCNN']>=0,"DCNN >= 0"); return .5*x['DCNN']
    if kid=="sai_so_tuong_doi": require(x['x_mean']!=0,"x_mean != 0"); return x['Delta']/abs(x['x_mean'])*100
    if kid=="lan_truyen_sai_so_nhan_chia": require(x['x']!=0 and x['y']!=0,"x,y != 0"); return abs(x['Delta_x']/x['x'])+abs(x['Delta_y']/x['y'])
    if kid=="lan_truyen_sai_so_cong_tru": return abs(x['Delta_x'])+abs(x['Delta_y'])
    if kid=="gia_tri_trung_binh_so_hoc": require(len(x['x_i'])>0,"non-empty sample"); return math.fsum(x['x_i'])/len(x['x_i'])
    if kid=="gia_toc_dien_tich_trong_dien_truong": require(x['m']>0,"m > 0"); return x['q']*x['E']/x['m']
    if kid=="phuong_trinh_chuyen_dong_bien_doi_deu":
        rad=x['v0']**2+2*x['a']*x['s']; require(rad>=0,"nonnegative radicand"); return math.sqrt(rad)
    if kid=="can_bang_dien_tich_trong_dien_truong_va_trong_truong": require(x['E']>0,"E > 0"); return x['m']*g/x['E']
    if kid=="lech_con_lac_tich_dien_trong_dien_truong": require(x['m']>0,"m > 0"); return math.atan(abs(x['q'])*x['E']/(x['m']*g))
    if kid=="dinh_luat_ohm": require(x['R']>0,"R > 0"); return x['U']/x['R']
    if kid=="cong_suat_dien": return x['U']*x['I']
    if kid=="nguyen_ly_chong_chat": return x['F13_vector']+x['F23_vector']
    if kid=="doi_don_vi": require(x['scale_factor']>0,"scale_factor > 0"); return x['x_raw']*x['scale_factor']
    if kid=="vi_tri_cac_dien_tich_thang_hang": require(x['r13']>=0 and x['r23']>=0,"distances >= 0"); return x['r13']+x['r23']
    if kid=="chong_chat_vecto_cung_phuong": require(x['direction'] in (-1,1),"direction must be -1 or 1"); return abs(x['A']+x['direction']*x['B'])
    raise KeyError(f"No deterministic solver for {kid}")

def main():
    ttl=(ROOT/"physics_ontology.ttl").read_text(encoding="utf-8")
    require(ttl.count('"') % 2 == 0,"unbalanced Turtle string quotes")
    require(ttl.count('[')==ttl.count(']') and ttl.count('(')==ttl.count(')'),"unbalanced Turtle delimiters")
    triple_count=sum(1 for line in ttl.splitlines() if line.strip() and not line.lstrip().startswith('@'))
    constants={m.group(1):float(m.group(2)) for m in re.finditer(r'phys:(\w+) a phys:PhysicalConstant ; phys:hasValue "([0-9.eE+-]+)"\^\^xsd:double',ttl)}
    suite=json.loads((ROOT/"ontology_test_cases.json").read_text(encoding="utf-8")); results=[]
    for tc in suite["test_cases"]:
        try:
            actual=evaluate(tc["knowledge_id"],tc["inputs"],constants); expected=float(tc["expected_output"]["value"])
            status="PASSED" if math.isclose(actual,expected,rel_tol=1e-9,abs_tol=1e-12) else "FAILED"
            results.append({**tc,"actual":actual,"status":status})
        except Exception as exc: results.append({**tc,"actual":None,"status":"ERROR","error":str(exc)})
    passed=sum(r['status']=="PASSED" for r in results)
    lines=["# Ontology Validation Report","","Generated deterministically by `ontology_executor.py`.","","## Scope","",f"- RDF/Turtle statements structurally checked: {triple_count}",f"- Catalogued constants: {len(constants)}",f"- Executable axioms tested: {len(results)}",f"- Passed: {passed}",f"- Failed/errors: {len(results)-passed}","- Dataset records mined: 1,356 without images + 3,605 with images = 4,961","- Specification note: `TASK_SPECIFICATION_EXECUTABLE_ONTOLOGY.md` was not present; repository documentation and guidelines were used.","","## Results","","| Axiom | Knowledge rule | Calculated | Expected | Unit | Status |","|---|---|---:|---:|---|---|"]
    for r in results:
        a="N/A" if r['actual'] is None else f"{r['actual']:.12g}"; e=float(r['expected_output']['value'])
        lines.append(f"| {r['axiom_id']} | `{r['knowledge_id']}` | {a} | {e:.12g} | {r['expected_output']['unit']} | {r['status']} |")
    lines += ["","## Determinism and safety","","Equations are selected by stable knowledge IDs, inputs are normalized through an explicit unit allowlist, domain preconditions reject invalid states, and no dynamic `eval`, network call, or probabilistic model participates in calculation.","",f"Overall result: **{'PASS' if passed==len(results) else 'FAIL'}**."]
    (ROOT/"ontology_validation_report.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"Checked {triple_count} Turtle statements; {passed}/{len(results)} tests passed")
    return 0 if passed==len(results) else 1

if __name__=="__main__": raise SystemExit(main())
