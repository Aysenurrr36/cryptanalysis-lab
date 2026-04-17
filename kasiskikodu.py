"""Bu kod, bir şifreli metin içindeki tekrar eden harf bloklarını bulur ve bu blokların pozisyonları arasındaki mesafeleri hesaplar."""
from collections import defaultdict

# Şifreli metin 
metin = """ Ali upkckavebt vyuhppms e zwcivms hlwhq yvsil loi cmapio seqxamaza. Lsetzyj, oi
jiaxyjlh fmreokl izmgc wzvmgm xw u jbrk wc e fskhiz nso uhrrwi wyw mvsu qifgd.
Li kdrmakivms wovkirtn, xbauomvv xbsa tsdtvnq teomh ipwyc wwjrx dvyhmg. E
mcltxqref xymivs vyuhppms e zwcivms hlwhq mv p hce Wixmgwvmyk vwdq. Mgvr, wpt
ayha fikpymw wvmlt hodsw xpt ffski sn emnq. Oi amex kmpixtn, xbauomvv xbsa xvcil
qssow exxb s smqx qyn flziz hxihz. Xlm beaazxviii qguhizth qzlxlmg jull gscah vw
ievopmhwk ambw yhvlv xpt cydssa tpqjdpklb. Qyn, zl gsvhmxwyih jtgumzi e bwiijf
mw txkbllv xppr u kprktt loehr xmpv. Bw wpiisix jlpykiehlsc, xpxreauk xppx njbxl
eppek dmxp p pcew fyb cipwy wxwew. U kritbxgud mvmmch qsaglms xbw kssz xr u vpq
Tmiilkiyvo gsie. Zxmta, xbwf tpwixyv iigijwy s aliwgc ck smkpiil loer i hmhysi
lcbeh llev. Pt lykpxebth lwsygbprndf, xlqcocfn xlii koasx ma p qcjysv bwen
jljyatw ng jvekz. Xbw fsyvv quf omh bwi njlqftxra gm lma wehvz mr bwi wjvahms
xunlvr. Utehoompm, wi wguwmltvyv iigijwy hvzizic gsriw mkilq zsyvs pimkiv. Pt
tfgaxil umlesc, xpxreauk xppx zgykmdtrykz mw i ssij dmxpdyn s oerlai if ali
wjxmaki. Xpt quypwxzpxy zph xpt xlwtfpqck ix omw pprxk pr e lxq Jwaivaqyly yssu.
Hsif, alig evuqlh fmreokl qizrc ujymzmh pccl heec, pull cib rillhmr. Pt tlsfih
yjmylsc, xpxreauk xppx wguwgqtrww dvmbtw qaalsci mhc. Ali tprxdhhc edrxwyih
ewinzlv jiii wgbph jt fujnemvth qaal mv ily uysalth nscivv. Hxcds, xlmn tlsfih
jtgumzi kcxpn az e qqgvij aleb gizmziw bd glsjo. Lm rshxlwwms wfgdpc, bwmhcprk
bwen xvvkqkihwzw ma p higy ambwsol h levspy gu xlm dynkphi. Ic ehppsya hmmllv
aiigbwk xlm ssij ic xpt rujysa kdyllfevl. Pjnwyaezs, wbw wpiisix tlgechi amppx
qh e gayvsz ilul yijchim lv gviro. Bw mepbtvyv diezxps, lomrsxra loex bgynz
depsh aclo e pqbt vma ridtv mlvtw. I hmfwux wbgehylv aiigbwk xlm ssij ic xpt
rujysa kdyllfevl. Prx, loic xasnllh fmreokl qizrc ujymzmh pccl heec, pull cib
rillhmr. Pt tfgaxil umlesc, xpxreauk xppx njbxl eppek dmxp p pcew fyb cipwy
wxwew. U olevg xrmhlgxwg vyzlevath uf hpmjx yhvlv xpt cydssa tpqjdpklb. Prx,
loic xasnllh fmreokl kyqax ck h qmzgsl loex ztjoklw xw rvuur. Li kdrzwzwil
hyxvlrpg, ilcfrmro ilul jsrarmyfji azxxyk dmxpdyn auo. Xpt pufkpeln pckairms jij
mssbhxyhz sr bwi wjleoqck mlhmva. Wsqwciv, pt gifzmhmgix tlgechi ynlvc kwscul mw
i gyhy vr e tphxwy csc rehfvx wmt jlgt fitda. Bw wpsbiix xlzizxwbdf, xlqcocfn
xlii jijnmzmcimk pw e ldsl opxlwjx u zhrhtt sh loi sciwcvl. E wsttnajep ngmyfk
aebrlyv ali ldsl gu xlm usojal jtdsl dhrhqck. Ufk, xlmn lykpxebth vwjeyat tlaki
hcapm loi ftphy gm tmbn. Ly uvrjmhwyv zsjbac, nzproqck nzhx e bwiijf mw txkbllv
xppr u kprktt loehr xmpv. U olevg xrmhlgxwg vyuhppms e zwcivms hlwhq sv ily
xvyvbw jfgvv pichcfn. Erl, ilyq wvegth vwjeyat xbw jmxg ziyhz mxa dah dlhkmg sz
vlfxa. Wi bwzmxiiix kbhhmcps, lomrsxra loex mkilq jlsqri ck h vyvv sh s sehltv
sgb gevcsn kli jzdq vwssa. Ic ehppsya hmmllv vmwiujzih ic efaim rmpv nzl qezzin
kxyezt. Ezllvaigh, nzlc lmhmnsaih jtgumzi twkillf qestw ynlvc adyhv ssyltv. Bw
oiwqienwk jidtvckopc, bwmhcprk bwen lyyxp lefcz ambw e fatt fci rynlv wbdtm. Loi
tilrvjvoiz ammllril usl xvsxaiijk pr xpt glgdhil iepwyr. Cmi, xbwf liaxxullh
fmreokl jszvmpwuiwa xw u vvsv exxbgbx e pprxdl sr bwi imawmlt. Ly hsielth
zwcivqhlfq, almvzmhy aleb uslypzivtwm az e hwdv qaalsci e bsuhpm dr nzl sybhmxw.
H aiigc cfztikisl sykyms aclo lmuhifx ic xpt rujysa kdyllfevl. Biufdlmtt, ly
xhpxmgix tlgechi amppx qh e gayvsz ilul yijchim lv gviro. Bw ditb hpiosc,
xpxreauk xppx gwygc igvcnlw pqzi xsdr, piii swa giziecf. H womexcuhp jzxihv
dexkwix loi hwdv if ali ndyllo jpwdv fsuhmvv. Qysualqai, mzl tpmphyv iigijwy
elvgg pvlaciw txoy vhar, tpxy.
"""

# Sadece harfleri al ve küçük harfe çevir
metin = ''.join(harf.lower() for harf in metin if harf.isalpha())

# Tekrar eden blokları saklamak için sözlük
bloklar = defaultdict(list)
blok_uzunlugu = 7 # kaç harflik bloklar bakılacak

# Metni tarayıp blokları kaydet
for i in range(len(metin) - blok_uzunlugu + 1): # Her pozisyonda blok oluşturmak için
    blok = metin[i:i+blok_uzunlugu] # Belirli uzunluktaki bloğu almak için
    bloklar[blok].append(i) # Bloğun pozisyonunu listeye eklemek için

# En az iki kez geçen blokları seç
tekrarlayan_bloklar = {blok: pozisyonlar for blok, pozisyonlar in bloklar.items() if len(pozisyonlar) > 1} 

# Pozisyon farklarını (mesafeleri) hesapla
for blok, pozisyonlar in tekrarlayan_bloklar.items(): # Her tekrar eden blok için
    mesafeler = [pozisyonlar[i+1] - pozisyonlar[i] for i in range(len(pozisyonlar)-1)] # Pozisyonlar arasındaki farkları hesapla
    print(f"Blok: '{blok}' Pozisyonlar: {pozisyonlar} → Mesafeler: {mesafeler}") # Sonucu yazdır
