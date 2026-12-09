"""Summarize original QC exports without reading EEG signal arrays."""
from pathlib import Path
import argparse
import csv
import json
import statistics


def summarize(qc_root, division, metadata, output):
    with division.open(encoding='utf-8-sig', newline='') as file:
        subjects = [row['Subject'] for row in csv.DictReader(file)]
    assert len(set(subjects)) == len(subjects) == 69
    with metadata.open(encoding='utf-8-sig',newline='') as file:
        event_counts = {(r['Subject'],r['Paradigm']): (json.loads(r['EventCounts']),json.loads(r['AcceptedCodeCounts']))
                        for r in csv.DictReader(file) if r['Stage']=='current'}
    all_groups = {code: [] for code in [7, 8, 9, 10, 11]}
    contexts = [('Left', [7, 8]), ('Random', [9, 10, 11])]
    for subject in subjects:
        for name, codes in contexts:
            files = list((qc_root/subject).glob(f'*{name}*AcceptedTrials.csv'))
            assert len(files)==1, (subject, name, files)
            with files[0].open(encoding='utf-8-sig', newline='') as file:
                rows = list(csv.DictReader(file))
            assert len({row['SourceEventID'] for row in rows}) == len(rows)
            assert {int(row['EventType']) for row in rows} == set(codes)
            for code in codes:
                group = [r for r in rows if int(r['EventType'])==code]
                assert all(int(row['Accepted']) in (0,1) for row in group)
                accepted = sum(row['Accepted']=='1' and row['HasNonFinite']=='0' for row in group)
                recorded, audit_accepted = event_counts[subject,name]
                assert recorded[str(code)] >= len(group) >= accepted == audit_accepted[str(code)]
                all_groups[code].append((recorded[str(code)],len(group),accepted))
    labels = {7:'Fixed-left standard',8:'Fixed-left deviant',9:'Random-ear standard',10:'Random-ear left deviant',11:'Random-ear right deviant'}
    result = []
    for code, pairs in all_groups.items():
        total, exported, accepted = map(list,zip(*pairs))
        result.append(dict(EventCode=code, Condition=labels[code], Participants=len(pairs), MeanRecorded=statistics.mean(total),
                           MeanQCRecords=statistics.mean(exported), MeanAccepted=statistics.mean(accepted),
                           SDAccepted=statistics.stdev(accepted), MinAccepted=min(accepted), MaxAccepted=max(accepted),
                           MeanNotInAcceptedPoolPercent=statistics.mean(100*(n-a)/n for n,_,a in pairs),
                           PooledNotInAcceptedPoolPercent=100*(sum(total)-sum(accepted))/sum(total),
                           TotalRecorded=sum(total), TotalQCRecords=sum(exported), TotalAccepted=sum(accepted)))
    with output.open('w',encoding='utf-8',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=list(result[0]));writer.writeheader();writer.writerows(result)
    for row in result:
        print(row)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('qc_root',type=Path)
    ap.add_argument('division',type=Path)
    ap.add_argument('metadata',type=Path)
    ap.add_argument('output',type=Path)
    summarize(**vars(ap.parse_args()))
