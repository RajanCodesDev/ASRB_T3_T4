# -*- coding: utf-8 -*-
"""Save a quiz result JSON into the QUIZ_SYSTEM and update progress + topic index.
Usage: python build/quiz_save_result.py <topic_id> <result_json_path>
   or: python build/quiz_save_result.py <topic_id>  (reads JSON from stdin)
"""
import os, sys, io, json, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(ROOT, 'ICAR_ASRB_2026_COMPLETE_PREPARATION', 'QUIZ_SYSTEM')
PROG = os.path.join(Q, 'progress.json')
TOPICS_MD = os.path.join(Q, 'syllabus_topics.md')
RESULTS = os.path.join(Q, 'results')

def main():
    if len(sys.argv) < 2:
        print('Usage: quiz_save_result.py <topic_id> [result_json_path]'); sys.exit(1)
    tid = sys.argv[1]
    if len(sys.argv) >= 3:
        with io.open(sys.argv[2], encoding='utf-8') as f:
            res = json.load(f)
    else:
        res = json.load(sys.stdin)

    os.makedirs(RESULTS, exist_ok=True)
    # validate
    assert res.get('topic_id') == tid, 'topic_id mismatch: %s vs %s' % (res.get('topic_id'), tid)
    assert res.get('total_questions') == 15, 'total_questions must be 15'

    # save result file
    rpath = os.path.join(RESULTS, tid + '.json')
    io.open(rpath, 'w', encoding='utf-8').write(json.dumps(res, indent=2, ensure_ascii=False))

    # update progress.json
    with io.open(PROG, encoding='utf-8') as f:
        prog = json.load(f)
    found = False
    for t in prog['topics']:
        if t['id'] == tid:
            t['status'] = 'done'
            t['score_percent'] = res.get('score_percent')
            t['correct'] = res.get('correct')
            t['total'] = res.get('total_questions')
            t['date'] = res.get('date', datetime.date.today().isoformat())
            t['result_file'] = 'results/%s.json' % tid
            t['weak_points'] = res.get('weak_points', [])
            found = True
            break
    if not found:
        print('ERROR: topic %s not found in progress.json' % tid); sys.exit(1)
    io.open(PROG, 'w', encoding='utf-8').write(json.dumps(prog, indent=2, ensure_ascii=False))

    # update syllabus_topics.md row: replace 🔴 with ✅ and append score
    with io.open(TOPICS_MD, encoding='utf-8') as f:
        md = f.read()
    score = res.get('score_percent')
    correct = res.get('correct')
    total = res.get('total_questions')
    # find the row containing this topic id and replace the status cell
    lines = md.split('\n')
    out = []
    for line in lines:
        if ('`%s`' % tid) in line and '|' in line:
            # replace standalone 🔴 with ✅ score
            line = line.replace(' | 🔴 | ', ' | ✅ %.0f%% (%d/%d) | ' % (score, correct, total))
        out.append(line)
    io.open(TOPICS_MD, 'w', encoding='utf-8').write('\n'.join(out))

    # summary
    done = [t for t in prog['topics'] if t['status'] == 'done']
    pending = [t for t in prog['topics'] if t['status'] != 'done']
    print('Saved result: %s' % rpath)
    print('Topic %s -> DONE ✅  score %.1f%% (%d/%d)' % (tid, score, correct, total))
    print('Progress: %d done ✅  |  %d pending 🔴  (of %d total)' % (len(done), len(pending), len(prog['topics'])))
    if pending:
        print('Next pending topics (first 5):', ', '.join(t['id'] for t in pending[:5]))

if __name__ == '__main__':
    main()
