"""Bu  fonksiyon, verilen metindeki harflerin tek tek sayısını döndürür."""
def harfSayma(metin):
    harf_sayaci = {} # Her harfin kaç defa geçtiğini tutacak boş bir sözlük oluşturmak için
    for harf in metin: # Metindeki her karakter tek tek gezmek için
        if harf.isalpha():  # Sadece harfleri saymak için
            harf = harf.lower()  # Büyük/küçük harf farkını kaldırmak için (hepsi küçük harfe çevriliyor)
            if harf in harf_sayaci: # Harf zaten sözlükte varsa sayacını artır
                harf_sayaci[harf] += 1
            else:                # Harf sözlükte yoksa, o harfi sözlüğe ekle ve sayısını 1 yap
                harf_sayaci[harf] = 1
    print(harf_sayaci)
harfSayma("""Hsm ydipydpc sep hsm humkryeig jf sez sdipz ei d pek Amhmuzrbug ujjk. Sjnmqmu,
hsmc ayjhhmp rmvdbzm mqmuc vsjevm ez d ubig ji d ydppmu cjb vdiijh zmm fujk
rmyjn. Sm aymdpmp xbemhyc, hseioeig hsdh gbeyh ez d keuuju hsdh umfbzmz hj
vudvo. D nmduc eizamvhju umsmduzmp di dyere ei d pek Amhmuzrbug ujjk. Dh ydzh,
sm vjifmzzmp rmvdbzm fjugeqmimzz ez d pjju nehsjbh d sdipym ji hsm jbhzepm. Sm
umzjyqmp feukyc, hseioeig hsdh fjugeqmimzz ez d pjju nehsjbh d sdipym ji hsm
jbhzepm. Hsm cjbig kdi huemp hj zeymivm hsm ajbipeig ei sez vsmzh ji hsm
vumdoeig zhdeuz. Cmh, zsm umzjyqmp rmvdbzm hubhs ndyoz nehs d yeka rbh imqmu
zhjaz. Sm aymdpmp guekyc, hseioeig hsdh vjizvemivm nuehmz nehsjbh eio. D zeymih
zhudigmu njipmump nsmhsmu fdhm vjbyp rm rdugdeimp nehs ei d pek Amhmuzrbug ujjk.
Cmh, sm vjifmzzmp rmvdbzm kmuvc duueqmz yeom pdni, ydhm cmh vmuhdei. Sm ayjhhmp
umybvhdihyc, hseioeig hsdh gbeyh ez d keuuju hsdh umfbzmz hj vudvo. Hsm
kdgezhudhm dugbmp nehs sekzmyf ji hsm fjbuhs fyjju ydipeig. Cmh, sm vjizepmump
rmvdbzm gbeyh ez d keuuju hsdh umfbzmz hj vudvo. Sm audcmp nmdueyc, hseioeig
hsdh d hsmjuc ez yegshmu hsdi d zeigym sbkdi hmdu. Hsm zhbpmih vjbihmp sez ydzh
vjeiz dh hsm ajyevm zhdheji. Zjji, sm vjizepmump rmvdbzm vjizvemivm nuehmz
nehsjbh eio. Sm smzehdhmp imuqjbzyc, hseioeig hsdh auepm pbyyz hsm rydpm jf
aehc. D zomahevdy fuemip dugbmp nehs sekzmyf imdu hsm kduomh zxbdum. Zjji, zsm
umzjyqmp rmvdbzm vjizvemivm nuehmz nehsjbh eio. Sm vjizepmump zbppmiyc, hseioeig
hsdh auepm pbyyz hsm rydpm jf aehc. Hsm zhbpmih umsmduzmp di dyere ji hsm
vumdoeig zhdeuz. Zjji, zsm aymdpmp rmvdbzm ajqmuhc kdomz mqmuc zjbip yjbpmu. Sm
ayjhhmp nmdueyc, hseioeig hsdh d hsmjuc ez yegshmu hsdi d zeigym sbkdi hmdu. Hsm
ydipydpc huemp hj zeymivm hsm ajbipeig ei sez vsmzh imdu hsm kduomh zxbdum.
Dip,.
""")
