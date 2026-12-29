"""The smallest driver that holds a conversation. Put your own LLM into answer(); the rest can stay.   python3 web_driver.py, then open index.html?driver=ws://localhost:8422"""
from web_link import Aiava
def answer(text):
    """Gives the reply piece by piece, as your LLM writes it. It starts on the first complete sentence."""
    yield '[Attentive] [you] You said: '; yield text.rstrip('.!?') + '. '; yield '[Amused] I have *nothing* clever to add. '; yield 'My driver has no LLM yet.'
aiava, turn = Aiava(), 0
for r in aiava.reports():
    if r.get('report') == 'ready': print('aiava is there.' if r['sound'] else 'aiava is there. Click once on the page, so the browser allows sound.', flush=True)
    if r.get('report') == 'heard':
        turn += 1; print('heard:', r['text'], flush=True); aiava.send(do='presence', state='working')
        for piece in answer(r['text']): aiava.send(do='say', id=f'turn{turn}', text=piece, more=True)
        aiava.send(do='say', id=f'turn{turn}', text='')
    if r.get('report') in ('refused', 'dropped'): print(r, flush=True)
