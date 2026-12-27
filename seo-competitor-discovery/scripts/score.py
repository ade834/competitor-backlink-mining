#!/usr/bin/env python3
"""Deterministic SERP discovery ranking. Standard library only."""
import argparse, collections, json, pathlib
from fractions import Fraction

def tier(rank):
    return 5 if 1 <= rank <= 3 else 3 if 4 <= rank <= 10 else 1 if 11 <= rank <= 20 else 0

def evaluate(payload):
    rows, profiles = payload["rows"], payload["profiles"]
    all_queries = list(dict.fromkeys(row["keyword"] for row in rows))
    by_query = collections.defaultdict(list)
    best = collections.defaultdict(dict)
    for row in rows:
        rank = int(row["rank"])
        if not 1 <= rank <= 20 or not row["domain"] or not row["url"]:
            raise ValueError(f"Invalid evidence row: {row}")
        by_query[row["keyword"]].append(rank)
        domain = row["domain"]
        best[domain][row["keyword"]] = min(rank, best[domain].get(row["keyword"], 21))
    for query, ranks in by_query.items():
        if sorted(ranks) != list(range(1, 21)):
            raise ValueError(f"Missing or duplicate positions for {query}: {ranks}")
    def make_profile(groups):
        group_queries = [q for g in groups for q in g["queries"]]
        if len(group_queries) != len(set(group_queries)):
            raise ValueError("A query must belong to one group in a profile")
        if not all(q in by_query for q in group_queries):
            raise ValueError("Unknown or incomplete query in profile")
        total_weight = sum(Fraction(str(g["weight"])) for g in groups)
        if total_weight <= 0 or any(Fraction(str(g["weight"])) <= 0 or not g["queries"] for g in groups):
            raise ValueError("Each group needs a positive weight and at least one query")
        output = []
        for domain, hits in best.items():
            vals = {q: hits[q] for q in group_queries if q in hits}
            if not vals:
                continue
            score, fine, group_scores = Fraction(0), Fraction(0), {}
            for g in groups:
                qs = g["queries"]
                w = Fraction(str(g["weight"])) / total_weight
                bucket = sum(tier(hits[q]) for q in qs if q in hits)
                linear = sum(21-hits[q] for q in qs if q in hits)
                part = Fraction(bucket, 5 * len(qs))
                score += 100 * w * part
                fine += 100 * w * Fraction(linear,20 * len(qs))
                group_scores[g["name"]] = round(float(part*100), 3)
            output.append({"domain":domain,"score":round(float(score),3),"fine":round(float(fine),3),
                "frequency":len(vals),"top3":sum(v<=3 for v in vals.values()),"top10":sum(v<=10 for v in vals.values()),
                "best":min(vals.values()),"ranks":vals,"group_scores":group_scores})
        return sorted(output, key=lambda x:(-x["score"],-x["fine"],-x["frequency"],x["best"],x["domain"]))
    return {"queries":all_queries, "query_count":len(all_queries),"domain_count":len(best),
            "row_count":len(rows), "profiles":{name:make_profile(groups) for name,groups in profiles.items()}}
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("data",type=pathlib.Path)
    parser.add_argument("output",type=pathlib.Path)
    args=parser.parse_args()
    data=json.loads(args.data.read_text(encoding="utf-8"))
    result=evaluate(data)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f'Validated {result["row_count"]} rows, {result["query_count"]} search queries, {result["domain_count"]} domains.')
