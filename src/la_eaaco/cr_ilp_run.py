import csv, sys
from concurrent.futures import ProcessPoolExecutor
from .cr_pilot import instance
from .cr_ilp import ilp_f1, ilp_f3_bound

def job(a):
    t, k, s = a
    inst = instance("data", t, k, s)
    r1 = ilp_f1(inst, 600); r3 = ilp_f3_bound(inst, 120)
    return {"topology": t, "K": k, "seed": s, "f1_opt": r1["objective"], "f1_status": r1["status"],
            "f1_seconds": r1["seconds"], "f3_lb": r3["f3_lower_bound"], "f3_status": r3["status"]}

if __name__ == "__main__":
    jobs = [(a.split(":")[0], int(a.split(":")[1]), 0) for a in sys.argv[2].split(",")]
    with open(sys.argv[1], "w", newline="") as f, ProcessPoolExecutor(2) as ex:
        w = csv.DictWriter(f, ["topology", "K", "seed", "f1_opt", "f1_status", "f1_seconds", "f3_lb", "f3_status"]); w.writeheader()
        for r in ex.map(job, jobs):
            w.writerow(r); f.flush(); print(r, flush=True)
