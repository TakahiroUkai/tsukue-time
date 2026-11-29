# ちがいさがし でんしゃ(うえ・したで3つちがう)
# ちがい: けむり(うえだけ) / うしろのまどの かず(3つと2つ) / くも と とり
def scene(top):
    s=[]
    s.append('<rect class="nf" x="1" y="1" width="98" height="56" rx="3" stroke-width="1"/>')
    # rails and ties
    s.append('<path class="nf" d="M3 52H97" stroke-width="1.2"/>')
    s.append('<path class="nf" d="%s" stroke-width="1"/>'%''.join('M%d 52V55'%x for x in range(6,96,9)))
    # sun
    s.append('<circle cx="14" cy="12" r="4.2"/>')
    s.append('<path class="nf" d="M14 4.6V6.2M14 17.8V19.4M6.6 12H8.2M19.8 12H21.4M8.8 6.8L9.9 7.9M19.1 16.1L20.2 17.2M8.8 17.2L9.9 16.1M19.1 7.9L20.2 6.8" stroke-width="1.1"/>')
    # cloud (top) / bird (bottom)
    if top:
        s.append('<path d="M32 17Q29.5 17 29.5 14.4Q29.5 11.8 32.5 11.8Q33.5 8 38 8.5Q42 8 43 11.8Q46.5 11.8 46.5 14.4Q46.5 17 44 17Z"/>')
    else:
        s.append('<path class="nf" d="M32 13Q35.5 8 39 13Q42.5 8 46 13" stroke-width="1.3"/>')
    # car 1 (3 windows)
    s.append('<rect x="8" y="31" width="26" height="16" rx="1.6"/>')
    for x in (11,18.5,26): s.append('<rect x="%s" y="35" width="5.5" height="5.5"/>'%x)
    s.append('<path class="nf" d="M8 44.5H34" stroke-width="1"/>')
    # car 2 (3 windows top / 2 windows bottom)
    s.append('<rect x="37" y="31" width="26" height="16" rx="1.6"/>')
    for x in ((40,47.5,55) if top else (40,55)): s.append('<rect x="%s" y="35" width="5.5" height="5.5"/>'%x)
    s.append('<path class="nf" d="M37 44.5H63" stroke-width="1"/>')
    # couplers
    s.append('<path class="nf" d="M34 42H37M63 42H66" stroke-width="1.4"/>')
    # engine
    s.append('<rect x="66" y="33" width="24" height="14" rx="3"/>')
    s.append('<rect x="70" y="36" width="6" height="5.5"/><rect x="79" y="36" width="6" height="5.5"/>')
    s.append('<rect x="80" y="26" width="6" height="7"/><rect x="78.5" y="24.5" width="9" height="2.6" rx="1"/>')
    s.append('<circle class="fb" cx="88.3" cy="43.5" r="1.3"/>')
    # smoke (top only)
    if top:
        s.append('<circle cx="85" cy="19.5" r="3"/><circle cx="90.5" cy="14" r="3.8"/>')
    # wheels
    for cx in (14,28,43,57,72,84):
        s.append('<circle cx="%d" cy="49.4" r="2.6"/><circle class="fb" cx="%d" cy="49.4" r=".7"/>'%(cx,cx))
    return '<svg class="art-svg" viewBox="0 0 100 58" style="width:100%%;display:block" role="img" aria-label="%s">%s</svg>'%(
        "でんしゃの え(うえ)" if top else "でんしゃの え(した) ちがいが 3つ ある",''.join(s))
h=('<div class="sh"><h2>ちがいさがし でんしゃ<small>3つ みつけよう</small></h2>'
 '<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:space-around;gap:2cqw">'
 +scene(True)+scene(False)+
 '</div><div class="foot"><span>みつけたら ○を つけよう</span><i></i></div></div>')
open("content/sheets/t-diff-train.html","w").write(h)
