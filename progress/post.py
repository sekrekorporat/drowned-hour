#!/usr/bin/env python3
"""THE DROWNED HOUR dev-status drop for Parvez (@haenemn), game loop standard section 12. Copied from
/work/unfired/progress/post.py. Posts in thread 38063 ("Sekre – The Drowned Hour") tagging @haenemn: loop round and
phase, the last SCORE line, latest commit, new QA shots (max 6) and a feedback ask. Silent when nothing changed.
Never posts reference frames (refs/), source downloads (art_src/) or SDK files (tools/). Off: touch /work/vn/progress/OFF."""
import glob, json, os, subprocess, time

ROOT = '/work/vn'
D = ROOT + '/progress'
STATE = D + '/state.json'
THREAD = 38063
TAG = '@haenemn'
LIVE = 'https://sekrekorporat.github.io/drowned-hour/'  # only shown once a DEPLOYED marker exists


def rel(p):
    return os.path.relpath(p, '/work')


def main():
    if os.path.exists(D + '/OFF'):
        return
    os.makedirs(D, exist_ok=True)
    try:
        st = json.load(open(STATE))
    except Exception:
        st = {'last': time.time(), 'sig': ''}  # first run: nothing counts as new
    last = st.get('last', 0)
    settle = time.time() - 60  # skip files still being written

    # only QA shots count as media: shots/ and loop/iter_*/shots/ (never refs/, art_src/, tools/, game assets)
    pool = glob.glob(ROOT + '/shots/**/*.png', recursive=True) + glob.glob(ROOT + '/loop/iter_*/shots/**/*.png', recursive=True) \
        + glob.glob(ROOT + '/loop/iter_*/shots/**/*.jpg', recursive=True)
    shots = [f for f in pool if last < os.path.getmtime(f) < settle and os.path.getsize(f) > 8000]
    sheets = [f for f in shots if 'sheet' in os.path.basename(f) or os.path.basename(f).startswith('vs_')]
    shots = sorted(sheets or shots, key=os.path.getmtime)[-6:]

    loop_line = ''
    try:
        ls = json.load(open(ROOT + '/loop/state.json'))
        n = int(ls.get('iteration', 1))
        loop_line = '🔁 round %d/%s · %s' % (n, ls.get('max_iterations', '?'), ls.get('phase', ''))
        for k in (n, n - 1):
            f = ROOT + '/loop/iter_%02d/eval.md' % k
            if os.path.exists(f):
                loop_line += '\n📊 round %d: %s' % (k, open(f).readline().strip()[:220])
                t = ROOT + '/loop/iter_%02d/try.md' % k  # STANDARD 13.9: the LEAD's human check, in the status post
                if os.path.exists(t):
                    loop_line += '\n👉 ' + ' '.join([x.strip() for x in open(t).read().splitlines() if x.strip()][:2])[:310]
                break
    except Exception:
        pass

    log = ''
    try:
        log = subprocess.run(['git', '-C', ROOT, 'log', '-1', '--pretty=%ad %s', '--date=format:%m-%d %H:%M'],
                             capture_output=True, text=True, timeout=10).stdout.strip()[:160]
    except Exception:
        pass
    codef = [f for f in glob.glob(ROOT + '/game/**/*.rpy', recursive=True) if os.path.isfile(f)]
    newest_mtime = max((os.path.getmtime(f) for f in codef), default=0)

    sig = f"{log}|{len(codef)}|{int(newest_mtime)}|{len(shots)}"
    if sig == st.get('sig') and not shots:
        return  # nothing changed -> stay quiet
    if not st.get('sig'):  # first run only records the baseline
        st['sig'] = sig
        st['last'] = time.time()
        json.dump(st, open(STATE, 'w'))
        return

    newest = max([last, newest_mtime] + [os.path.getmtime(f) for f in shots])
    mins = int((time.time() - newest_mtime) / 60) if newest_mtime else 0
    cap = f"{TAG} 🌊 The Drowned Hour · dev update {time.strftime('%H:%M')}\n"
    if loop_line:
        cap += loop_line + "\n"
    if log:
        cap += f"latest commit: {log}\n"
    cap += f"{len(codef)} script files · last change {mins}m ago"
    if os.path.exists(D + '/DEPLOYED'):
        cap += f"\nPlay: {LIVE}"
    cap += "\n💬 feedback? reply here: what to tweak, add, cut."

    acts = []
    if len(shots) > 1:
        media = [{'type': 'photo', 'media': 'workspace:' + rel(f)} for f in shots]
        media[0]['caption'] = cap[:1000]
        acts.append({'do': 'api', 'method': 'sendMediaGroup', 'params': {'message_thread_id': THREAD, 'media': media}})
    elif shots:
        acts.append({'do': 'api', 'method': 'sendPhoto', 'params': {
            'message_thread_id': THREAD, 'photo': 'workspace:' + rel(shots[0]), 'caption': cap[:1000]}})
    else:
        acts.append({'do': 'api', 'method': 'sendMessage', 'params': {'message_thread_id': THREAD, 'text': cap}})
    st['last'] = newest
    st['sig'] = sig
    json.dump(st, open(STATE, 'w'))
    print(json.dumps({'actions': acts}))


main()
