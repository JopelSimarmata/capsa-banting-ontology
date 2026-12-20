import os, rdflib
NS="http://example.org/capsa-banting#"
VAL={'3':3,'5':5,'8':8,'10':10,'J':11,'Q':12,'K':13,'As':14,'2':15}
Q=open('query_cq2.rq').read()
# (id, judul, pair milik Budi, kombinasi lawan, hasil yang diharapkan manual)
S=[
("S1","Dasar (skenario artikel)",["5","10","As"],("Pair","8"),"Pair10"),
("S2","Tidak ada Pair yang menang",["5","8"],("Pair","10"),"(kosong)"),
("S3","Pilih yang terendah, bukan terkuat",["10","As"],("Pair","5"),"Pair10"),
("S4","Hanya satu kandidat menang",["5","As"],("Pair","10"),"PairAs"),
("S5","Lawan memegang Pair tertinggi",["5","10","As"],("Pair","As"),"(kosong)"),
("S6","Nilai baru (K dan 2) tanpa ubah query",["8","K","2"],("Pair","As"),"Pair2"),
("S7","Nilai sama dengan lawan (butuh aturan jenis kartu)",["8","10"],("Pair","8"),"Pair8*"),
("S8","Lawan memainkan Single",["5","10"],("Single","8"),"(kosong, benar hanya karena Budi tak punya Single)"),
("S9","Dua Pair bernilai sama sebagai kandidat",["8a","8b"],("Pair","5"),"Pair8a atau Pair8b"),
]
suits=["Sekop","Hati","Wajik","Keriting"]
def build(sid,pairs,opp):
    L=["@prefix ex: <%s> ."%NS,"@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .",
       "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .","",
       "ex:Budi a ex:Pemain .","ex:Jopel a ex:Pemain .",
       "ex:Giliran001 a ex:Giliran ; ex:pemainAktif ex:Budi ; ex:kombinasiLawan ex:KombLawan ."]
    used=set()
    def comb(name,typ,val,sidx):
        s1,s2=suits[sidx],suits[sidx+1] if typ=="Pair" else None
        used.add(val)
        cards=[f"ex:Kartu{val}{s1}"]
        L.append(f"ex:Kartu{val}{s1} a ex:Kartu ; ex:memilikiNilai ex:Nilai{val} .")
        if typ=="Pair":
            cards.append(f"ex:Kartu{val}{s2}")
            L.append(f"ex:Kartu{val}{s2} a ex:Kartu ; ex:memilikiNilai ex:Nilai{val} .")
        L.append(f"ex:{name} a ex:{typ} ; ex:terdiriDari {', '.join(cards)} .")
    for p in pairs:
        v=p.rstrip('ab'); idx=2 if p.endswith('b') else 0
        name="Pair"+p
        comb(name,"Pair",v,idx)
        L.append(f"ex:Budi ex:memilikiKombinasi ex:{name} .")
    t,v=opp
    # kartu lawan memakai suit berbeda dari Budi agar individu tidak bentrok
    s1,s2="Hati","Wajik"
    used.add(v)
    nm="KombLawan"
    L.append(f"ex:Kartu{v}Lawan1 a ex:Kartu ; ex:memilikiNilai ex:Nilai{v} .")
    cards=[f"ex:Kartu{v}Lawan1"]
    if t=="Pair":
        L.append(f"ex:Kartu{v}Lawan2 a ex:Kartu ; ex:memilikiNilai ex:Nilai{v} .")
        cards.append(f"ex:Kartu{v}Lawan2")
    L.append(f"ex:{nm} a ex:{t} ; ex:terdiriDari {', '.join(cards)} .")
    L.append("ex:Jopel ex:memilikiKombinasi ex:KombLawan .")
    for v in sorted(used,key=lambda x:VAL[x]):
        L.append(f"ex:Nilai{v} a ex:NilaiKartu ; ex:angkaKekuatan {VAL[v]} .")
    return "\n".join(L)+"\n"
rows=[]
for sid,jud,pairs,opp,exp in S:
    ttl=build(sid,pairs,opp); open(f"{sid}.ttl","w").write(ttl)
    g=rdflib.Graph(); g.parse(data=ttl,format="turtle")
    res=[(str(r[0]).split('#')[1],int(r[1])) for r in g.query(Q)]
    rows.append((sid,jud,pairs,opp,exp,res,len(g)))
    print(sid,jud,"| Budi:",pairs,"| lawan:",opp,"| diharapkan:",exp,"| hasil query:",res or "(kosong)","| triple:",len(g))
