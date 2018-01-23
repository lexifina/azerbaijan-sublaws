“İnformasiya sistemlərinin “www.azexport.az” internet portalına inteqrasiyası üçün Texniki Tələblər”in təsdiq edilməsi haqqında
AZƏRBAYCAN RESPUBLİKASI NAZİRLƏR KABİNETİNİN QƏRARI
“Azərbaycan Respublikasının diplomatik nümayəndəlikləri və konsulluqları vasitəsilə qeyri-rezidentlərə elektron imza sertifikatının verilməsi Qaydası”nın və “www.azexport.az” internet portalı haqqında Əsasnamə”nin təsdiq edilməsi barədə” Azərbaycan Respublikası Prezidentinin 2017-ci il 12 sentyabr tarixli 1598 nömrəli Fərmanının 4.5-ci bəndinin icrasını təmin etmək məqsədi ilə Azərbaycan Respublikasının Nazirlər Kabineti qərara alır:
1. “İnformasiya sistemlərinin “www.azexport.az” internet portalına inteqrasiyası üçün Texniki Tələblər” təsdiq edilsin (əlavə olunur).
2. “www.azexport.az” internet portalının iştirakçıları portala qoşulmalı olan informasiya sistemlərinin bu qərarın 1-ci hissəsi ilə təsdiq edilmiş Texniki Tələblərə uyğunluğunu təmin etsinlər.
Azərbaycan Respublikasının Baş naziri Artur Rasi-zadə
Bakı şəhəri, 19 yanvar 2018-ci il
№ 17
 | Azərbaycan Respublikası Nazirlər Kabinetinin 2018-ci il 19 yanvar tarixli 17 nömrəli qərarı ilə təsdiq edilmişdir.
İnformasiya sistemlərinin www.azexport.az internet portalına inteqrasiyası üçün
TEXNİKİ TƏLƏBLƏR
1. Ümumi müddəalar
1.1. Bu Texniki Tələblər “Azərbaycan Respublikasının diplomatik nümayəndəlikləri və konsulluqları vasitəsilə qeyri-rezidentlərə elektron imza sertifikatlarının verilməsi Qaydası”nın və “www.azexport.az” internet portalı haqqında Əsasnamə”nin təsdiq edilməsi barədə” Azərbaycan Respublikası Prezidentinin 2017-ci il 12 sentyabr tarixli 1598 nömrəli Fərmanının 4.5-ci bəndinin icrasını təmin etmək məqsədi ilə hazırlanmışdır.
1.2. Bu Texniki Tələblər informasiya sistemlərinin “www.azexport.az” internet portalına (bundan sonra - Portal) qoşulması üçün texniki tələbləri müəyyən edir.
2. Portala inteqrasiya üzrə ümumi tələblər
2.1. Portala inteqrasiya fiziki “VPN” (Virtual Private Network) yaradılmadan internet şəbəkəsi üzərindən həyata keçirilir.
2.2. Portala inteqrasiya aşağıda göstərilən komponentlərdən təşkil olunur:
2.2.1. mərkəzi server;
2.2.2. təhlükəsizlik serveri;
2.2.3. uyğunlaşdırma (adaptasiya) serveri;
2.2.4. istifadəçi interfeysi;
2.2.5. lokal monitorinq stansiyası.
2.3. Mərkəzi server Portal tərəfdə fəaliyyət göstərir və aşağıdakıları təmin edir:
2.3.1. informasiya sistemlərinin qeydiyyatının aparılmasını;
2.3.2. təhlükəsizlik serverlərinin əlavə edilməsini və çıxarılmasını;
2.3.3. təhlükəsizlik siyasətinin həyat keçirilməsini;
2.3.4. ötürülən məlumatların arxivləşdirilməsini;
2.3.5. sorğu verən tərəfin xidmətdən istifadə etmə hüququnun yoxlanılması və icazəsiz girişin bloklanmasını;
2.3.6. təhlükəsizlik serverləri ilə aparılan mübadilə məlumatlarının şifrlənmə vasitəsilə məxfiləşdirilməsini.
2.4. Təhlükəsizlik serveri informasiya sistemləri ilə Portal arasında aparılan məlumat mübadiləsində vasitəçiliyi həyata keçirməklə aşağıdakıları təmin etməlidir:
2.4.1. məlumat mübadiləsinin təhlükəsiz kanal vasitəsilə ötürülməsini;
2.4.2. göndərilən məlumatların imzalanmasını və alınan məlumatların imzalarının yoxlanılmasını;
2.4.3. məlumatların şifrlənib imzalanması üçün Portal iştirakçılarına verilmiş sertifikatlardan istifadəni;
2.4.4. həyata keçirilən əməliyyatların qeydiyyat jurnallarının (loq faylların) aparılmasını.
2.5. Uyğunlaşdırma (adaptasiya) serveri sorğuların verilməsini və onlara təqdim edilən cavabların Portalın tələblərinə uyğun formaya çevrilməsini təmin etməlidir.
2.6. İstifadəçi interfeysi sistem istifadəçilərinin hüquqlarının idarə edilməsini təmin etməli və yalnız icazəsi olanlara həmin xidmətlərdən istifadə etmə imkanını yaratmalıdır.
2.7. Lokal monitorinq stansiyası Portal iştirakçılarının təhlükəsizlik serverinin vəziyyətinin izlənilməsini və informasiya sisteminin istifadə edilməsi haqqında statistik məlumatların toplanılmasını həyata keçirməlidir.
2.8. Təhlükəsizlik serveri vasitəsilə ötürülən məlumatlara lokal monitorinq stansiyasının giriş hüququ olmamalıdır.
2.9. Portala inteqrasiya edilən informasiya sisteminin internetə çıxışı təmin edilməlidir.
2.10. Portala inteqrasiya edilən informasiya sisteminin təhlükəsizliyi təmin edilməlidir.
2.11. Portala inteqrasiya edilən informasiya sisteminin server inzibatçısı təyin edilməlidir.
2.12. İnformasiya sistemlərinin Portala inteqrasiyası 2 müxtəlif üsulla həyata keçirilir:
2.12.1 bu Texniki Tələblərin 2.2.2-ci yarımbəndində göstərilmiş təhlükəsizlik serveri informasiya sisteminin komponenti olduğu halda:
2.12.1.1. Texniki Tələblərin 2.2.2-ci, 2.2.4-cü və 2.2.5-ci yarımbəndlərində qeyd olunan komponentlər Portal iştirakçılarının daxili şəbəkəsində quraşdırılmalı və onların təhlükəsizliyi şəbəkə- daxili sistemlərdə olan təhlükəsizlik səviyyəsindən aşağı olmamalıdır;
2.12.1.2. təhlükəsizlik serveri quraşdırılmalı və mərkəzi serverdə qeydiyyatdan keçirilməlidir;
2.12.1.3. təhlükəsizlik serverinin əməliyyat sistemi və onun proqram təminatı quraşdırılmalıdır;
2.12.1.4. şəbəkə interfeyslərinin konfiqurasiyaları müəyyənləşdirilməlidir;
2.12.1.5. təhlükəsizlik serverinin şifrləmə açarları generasiya edilməlidir;
2.12.1.6. şifrləmə açarının sertifikatına dair sorğu təşkil edilməlidir;
2.12.1.7. təhlükəsizlik serveri proqram və aparat səviyyəsində aşağıdakı minimal tələblərə cavab verməlidir:
2.12.1.7.1. “Intel”, “AMD” və ya digər “64-bit”, “iki nüvəli” mərkəzi prosessor (CPU);
2.12.1.7.2. “AES” təlimat dəstəyi;
2.12.1.7.3. operativ yaddaş - 2 GB;
2.12.1.7.4. fiziki yaddaş (sərt disk) - 10 GB;
2.12.1.7.5. şəbəkə interfeys kartı - 100 Mbit/s.
2.12.1.8. Statik “IP” ünvanlar konfiqurasiya olunmalıdır.
2.12.2. Bu Texniki Tələblərin 2.2.2-ci yarımbəndində göstərilmiş təhlükəsizlik serveri informasiya sisteminin komponenti olmadığı halda:
2.12.2.1. bu halda Texniki Tələblərin 2.2.2-ci, 2.2.4-cü və 2.2.5-ci yarımbəndlərində qeyd olunan komponentlər Portal iştirakçılarının daxili şəbəkəsində quraşdırılmır. Portal iştirakçısına mərkəzi təhlükəsizlik serverinə qoşulma imkanı yaradılır. Belə olduğu halda, informasiya mübadiləsinin aparılması bu Texniki Tələblərə uyğun həyata keçirilir.
2.13. Portala qoşulan informasiya sistemlərində informasiyanın mühafizəsi aşağıdakı əsas səviyyələr üzrə təmin olunmalıdır:
2.13.1. işçi yeri;
2.13.2. qurumun alt strukturları;
2.13.3. qurum.
2.14. Portala qoşulan informasiya sistemlərinin təhlükəsizlik sistemi aşağıdakı səviyyələrdə təmin olunmalıdır:
2.14.1. informasiyanın fiziki qorunması;
2.14.2. əlyetərlilik nəzarəti və fərdi identifikasiya;
2.14.3. məlumatların şifrlənməsi üçün açarlardan istifadə;
2.14.4. “Əks-sorğu” müdafiəsi.
2.15. Portala qoşulan informasiya sistemlərində identifikasiya və autentifikasiya aşağıdakılardan biri ilə həyata keçirilməlidir:
2.15.1. Portalın operatoru tərəfindən verilmiş identifikasiya vasitəsi;
2.15.2. gücləndirilmiş elektron imza (o cümlədən ASAN İmza) sertifikatı.
2.16. Sistemdən istifadə prosesində informasiya təhlükəsizliyi ilə bağlı baş verən problemlər haqqında məlumatlar Portalın operatoru tərəfindən qeydə alınmalı, saxlanılmalı, həmçinin səbəbləri araşdırılaraq müvafiq tədbirlər görülməlidir.
3. Sorğulara dair tələblər
3.1. İnformasiya sistemləri veb-servislər vasitəsilə sorğularla (sorğu və sorğuya cavab üçün nümunələr 1 nömrəli əlavədə verilmişdir) işləmə imkanına malik olmalıdır.
3.2. Sorğunun Portal vasitəsilə cavablandırılma vaxtı verilənlər bazasında xidmətin emalına və şəbəkə ilə məlumatların ötürülməsinə sərf edilmiş vaxt nəzərə alınmadan 5 (beş) saniyədən artıq olmamalıdır.
3.3. Təhlükəsizlik serveri saniyədə 60 sorğunun emalını təmin etməlidir.
3.4. Məlumatların ötürülməsində 2.12.1.7.5-ci yarımbəndin tələblərinə uyğun şəbəkə avadanlığından istifadə edilməlidir.
3.5. Sorğuların ötürülə və cavablandırıla bilinməsi üçün sorğu verən tərəfin təhlükəsizlik serveri Portalın təhlükəsizlik serverinin giriş siyahısında yer almalıdır.
3.6. Uyğunlaşdırma (adaptasiya) serverində xidmətlərin (veb-servislərin) qeydiyyata alınması üçün təhlükəsizlik serverinin istifadəçi interfeysi vasitəsilə həmin xidmətlərin “WSDL”-i (Web Services Description Language) əlavə edilməlidir.
3.7. Portala inteqrasiya üçün servislərin çağırılma ardıcıllığı aşağıdakı kimidir:
Məqsəd | Çağırılan servis | Məlumatların ötürülmə istiqaməti
Portaldan məlumat (ərizə, ödəniş məbləği və s.) almaq | getDocInfoAdapter Service | Portal à Portal iştirakçısı
Portala məlumat (ərizənin icra statusu, məhsulun qiyməti və s.) ötürmək | sendDocInfoAdapter Service | Portal iştirakçısı à Portal
3.7.1. sorğu verən tərəf Portalın “getDocInfoAdapterService” servisini çağırır;
3.7.2. “getDocInfoAdapterService” servisi ilə alınmış sənəd (sertifikat ərizəsi, təşviq məbləğinin alınması ərizəsi və s.) sorğu verən tərəfin sənəd dövriyyəsi sisteminə ötürülür və müvafiq qaydada nömrələnir;
3.7.3. nömrələnmiş sənəd və ilkin statusu, həmçinin sənədin hər yeni statusu “sendDocInfoAdapterService” servisi vasitəsilə Portala ötürülür;
3.7.4. sənədin son statusu (icra və ya imtina) və cavab sənədi (icra haqqında sertifikatı və ya imtina haqqında məktub) sorğu verən tərəfin elektron imza sertifikatı ilə imzalanaraq “sendDocInfoAdapterService” servisi (“Type” və veb-servislər 2 nömrəli əlavədə verilmişdir) vasitəsilə Portala ötürülür.
 | “İnformasiya sistemlərinin www.azexport.az internet portalına inteqrasiyası üçün TEXNİKİ TƏLƏBLƏR”ə 1 nömrəli əlavə
Sorğu nümunəsi
<soapenv:Envelopexmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xro="http://x-road.eu/xsd/xnet.xsd"xmlns:iden="http://x-road.eu/xsd/identifiers"
xmlns:xro1="http://namespace.az/xnet">
<soapenv:Header>
<xro:protocolVersion>4.0</xro:protocolVersion>
<xro:issue></xro:issue>
<xro:id>123456</xro:id>
<xro:userId>AZ</xro:userId>
<xro:service iden:objectType="SERVICE">
<iden:xnetInstance>roksnet</iden:xnetInstance>
<iden:memberClass>GOV</iden:memberClass>
<iden:memberCode>12345678</iden:memberCode>
<iden:subsystemCode>subsystemName</iden:subsystemCode>
<iden:serviceCode>methodName</iden:serviceCode>
<iden:serviceVersion>v1</iden:serviceVersion>
</xro:service>
<xro:client iden:objectType="SUBSYSTEM">
<iden:xnetInstance>roksnet</iden:xnetInstance>
<iden:memberClass>COM</iden:memberClass>
<iden:memberCode>23456789</iden:memberCode>
<iden:subsystemCode>subsystemName</iden:subsystemCode>
</xro:client>
</soapenv:Header>
<soapenv:Body>
<xro1:methodName>
<request>
<param1> </param1>
<param2> </param2>
<param3> </param3>
</request>
</xro1:methodName>
</soapenv:Body>
</soapenv:Envelope>
Cavab nümunəsi
<SOAP-ENV:Envelopexmlns:SOAP-ENV="http://schemas. xmlsoap.org/soap/envelope/"xmlns:id="http://x-road.eu/xsd/identifiers" xmlns:xrd="http://x-road.eu/xsd/xnet.xsd">
<SOAP-ENV:Header>
<xrd:client id:objectType="SUBSYSTEM">
<id:xnetInstance>roksnet</id:xnetInstance>
<id:memberClass>COM</id:memberClass>
<id:memberCode>23456789</id:memberCode>
<id:subsystemCode>subsystemName</id:subsystemCode>
</xrd:client>
<xrd:service id:objectType="SERVICE">
<id:xnetInstance>roksnet</id:xnetInstance>
<id:memberClass>GOV</id:memberClass>
<id:memberCode>12345678</id:memberCode>
<id:subsystemCode>subsystemName</id:subsystemCode>
<id:serviceCode>methodName</id:serviceCode>
<id:serviceVersion>v1</id:serviceVersion>
</xrd:service>
<xrd:userId>AZ</xrd:userId>
<xrd:id>123456</xrd:id>
<xrd:protocolVersion>4.0</xrd:protocolVersion>
<xrd:requestHash
algorithmId="http://www.w3.org/2001/04/xmlenc#sha512">WPOByJC9THpMEM0xh4UamdyhlS74XO2KBEZ01MWWKeUQ4Lw
92fIpjyuHlOzeqLWc6jO7qumhK8wa2jOSeRPEvg==</xrd:requestHash>
</SOAP-ENV:Header>
<SOAP-ENV:Body>
<a:methodName xmlns:a="http://cybernet.az/xnet">
<request>
<param1> </param1>
<param2> </param2>
<param3> </param3>
</request>
<response>
<param1> </param1>
<param2> </param2>
<param3> </param3>
</response>
</a:methodName>
</SOAP-ENV:Body>
</SOAP-ENV:Envelope>
 | “İnformasiya sistemlərinin www.azexport.az internet portalına inteqrasiyası üçün TEXNİKİ TƏLƏBLƏR”ə 2 nömrəli əlavə
Tiplər Type: “document”
Status | Adı | Təsvir | Tipi | Nümunə
M | docOid | sənədin ID-si | String | 598b1497d7d66
M | docType | sənədin növü | String | docTypeApp_1, docTypeApp_2
M | docNo | sənədin nömrəsi | String | 1711081907
M | docDate | sənədin tarixi | String | 10.10.2017
M | FİN | sənəd sahibinin FİN-i | String | 54XMK8L
O | attachments | sənədin FTP-dəki yerləri | List Type: attachment | -
M | workflows | sənədin workflow-ları | List Type: workflow | -
Type: “attachment”
Status | Adı | Təsvir | Tipi | Nümunə
M | path | sənədin FTP-dəki yeri | String | 2017/07/14/5968a70c5d305.xhtml
M | appDoc Type | faylın genişlənməsi | String | appDocType_1
M | attachDoc Type | skan edilmiş sənədin növü | String | attachDocType_1
Type: “workflow”
Status | Adı | Təsvir | Tipi | Nümunə
M | wfOid | sənədin növü | String | 135
M | wfState | sənədin nömrəsi | String | wfState_5
Type: “org”
Status | Adı | Təsvir | Tipi | Nümunə
M | orgId | qurumun ID-si | String | 9900550891
M | orgName | qurumun adı | String | ALAC MMC
Type: “user”
Status | Adı | Təsvir | Tipi | Nümunə
M | userId | istifadəçinin ID-si | String | 54XMK8L
M | name | istifadəçinin adı | String | Məmməd
M | surname | istifadəçinin soyadı | String | Babayev
M | middlename | istifadəçinin atasının adı | String | Məmməd
Veb-servislər
Servisi təqdim edən tərəf: Portal
Servisin adı: “getDocInfoAdapterService”
Sistemdə iştirak edən tərəflər sənədləri (ərizələri) bu servis vasitəsilə qəbul edirlər. Bu servisdə sənədin siyahısı qaytarılır. Hər bir sənədin bir neçə qoşma faylı ola bilər. Hər bir ərizə faylının kontentini əldə etmək üçün “getFtpFileAdapterService” servisindən istifadə olunur.
Input
Status | Adı | İzahı | Tipi | Nümunə
M | requestNumber | sorğunun unikal nömrəsi | String | 46546dfg5465
M | compID | sistemdə iştirak edən tərəfin identifikatoru | String | myCompID
O | token | sistemdə iştirak edən tərəfə verilmiş şifr | String | 54fdfgjj34fyt66
O | genParams | əlavə parametrlər | String | susmaya gorə boş olur
O | compPassword | sistemdə iştirak edən tərəfə verilmiş şifr | String | susmaya gorə boş olur
M | orgId | qurumun VOEN-i | String | 9900550891
Output
Status | Adı | İzahı | Tipi | Nümunə
O | documents | quruma aid olan sənədlər | List Type: document
O | transaction Number | unikal transaksiya nömrəsi | String | 77g1497d7d66
O | responseCode | xəta mesajının kodu | String | 0
O | response Message | xəta mesajı | String | Ok
Servisi təqdim edən tərəf: Portal
Service name: “sendDocInfoAdapterService”
Sistemdə iştirak edən tərəflər qəbul etdikləri sənədlərin icra statuslarını və cavab sənədlərini bu servis vasitəsilə göndərirlər. Servisdən istifadə etmək üçün ilk növbədə aşağıdakı “xml” strukturunun xanalarının doldurulması lazımdır. Sonra doldurulmuş “xml” strukturunun “Base64” kontenti servisin “mapFile” girişinə mənimsədilir.
<?xml version="1.0" encoding="UTF-8"?> -<toSign> <groupId/> <docIdExp>/html/body/span[position()=2]/text()</docIdExp> <docTypeExp>/html/body/span[position()=3]/text()</docTypeExp> <doc actionOwnerId="#actionOwnerId" isData="#isData" isAttachment="#isAttachment" appDocType="#appDocType" generateNumber="#generateNumber" isMain="#isMain" path="#path" docOid="#docOid" toBranchId="#toBranchId" toOrgId="#toOrgId" toUserId="#toUserId"/> </toSign>
Yuxarıdakı “xml” strukturunun açıqlaması:
Status | Adı | İzahı | Nümunə
1 | 2 | 3 | 4
M | actionOwnerId | sənədi icra edən istifadəçinin FİN-i | F70XMLK
M | isData | faylın parse olunması (faylın genişlənməsi XHTML olduqda 1, əks halda 0 alınır) | 1
M | isAttachment | icra statusu olduqda 1, sənəd olduqda 0 | 1
M | appDocType | faylın genişlənməsi | appDocType_1= XHTML appDocType_2= ADOC appDocType_3= EDOC appDocType_4=ZIP appDocType_5= OTHER
M | isMain | sənədin əsas olması | 1
M | path | sənəd və ya workflow-nun portalın ftp-dəki direktoriyası. Bu direktoriyanı almaq üçün “saveFileAdapterService”dən istifadə olunur | 2017/07/14/5968a70c5d305.xhtml
M | docOid | sənədin unikal nömrəsi | 1tj4y6knpm1042
O | toBranchId | qurumun şöbəsi | susmaya görə boş
M | toOrgId | növbəti icraçı qurumun VÖEN-ni. VÖEN-ni almaq üçün workflow-nun unikal nömrəsinə görə “getOrgListByWfStateAdapterService”dən istifadə edəcək | 1500504901
M | toUserId | növbəti icraçı qurumun istifadəçisi. Qurumun istifadəçisinin “toOrgId” atributu məlum olduqdan sonra qurumun “getUsersByOrgAdapter Service”dən istifadə edərək təyin olunur | 55XML7K
Input
Status | Adı | İzahı | Tipi | Nümunə
M | requestNumber | sorğunun unikal nömrəsi | String | 46546dfg5465
M | compID | sistemdə iştirak edən tərəfin identifikatoru | String | myCompID
M | token | sistemdə iştirak edən tərəfə verilmiş şifr | String | 54fdfgjj34fyt66
O | genParams | əlavə parametrlər | String | susmaya gorə boş olur
M | compPassword | sistemdə iştirak edən tərəfə verilmiş şifr | String | susmaya gorə boş olur
M | mapFile | metadata faylının base64 kontenti | String | FILE
Output
Status | Adı | İzahı | Tipi | Nümunə
M | transaction Number | unikal transaksiya nömrəsi | String | 77g1497d7d66
O | response Code | xəta mesajının kodu | String | 0
O | response Message | xəta mesajı | String | Ok
Servisi təqdim edən tərəf: Portal
Servisin adı: “getFtpFileAdapterService”
Sistemdə iştirak edən tərəflər “ftp” direktoriyasına uyğun faylın “Base64” kontentini bu servis vasitəsilə alır. Onun üçün servisin “filePath” girişinə ərizə faylının direktoriyası mənimsədilir. Bu servis “getDocİnfoAdapterService” servisindən qayıdan qoşma faylların kontentini oxumaq üçün istifadə olunur.
Input
Status | Adı | İzahı | Tipi | Nümunə
M | request Number | sistemdə iştirak edən tərəfin identifikatoru | String | 46546dfg5465
M | compID | sistemdə iştirak edən tərəfə verilmiş şifr | String | myCompID
M | token | sorğunun unikal nömrəsi | String | 54fdfgjj34fyt66
O | genParams | əlavə parametrlər | String | susmaya gorə boş olur
M | filePath | faylın direktoriyası | String | 2017/07/14/5968a70c5d305.xhtml
Output
Status | Adı | İzahı | Tipi | Nümunə
M | transactionNumber | Unikal transaksiya nömrəsi | String | 77g1497d7d66
M | responseCode | Xəta mesajının kodu | String | 0
M | responseMessage | Xəta mesajı | String | Ok
M | fileBase64 | Faylın base64 kontenti | String | FILE
Servisi təqdim edən tərəf: Portal
Servisin adı: “saveFileAdapterService”
Sistemdə iştirak edən tərəflər sənəd fayllarını portalın “ftp” serverinə bu servis vasitəsilə yazır və yazıldığı direktoriyanı alır. “sendDocİnfoAdapterService” servisi ilə sənəd və icra statuslarının göndərilməsində bu servisdən istifadə olunur.
Input
Status | Adı | İzahı | Tipi | Nümunə
M | request Number | sistemdə iştirak edən tərəfin identifikatoru | String | 46546dfg5465
M | compID | sistemdə iştirak edən tərəfə verilmiş şifr | String | myCompID
M | token | sorğunun unikal nömrəsi | String | 54fdfgjj34fyt66
O | genParams | əlavə parametrlər | String | susmaya gorə boş olur
O | filePath | faylın direktoriyası | String | 2017/07/14/5968a70c5d305.xhtml
M | fileBase64 | faylın base64 kontenti | String
Output
Status | Adı | İzahı | Tipi | Nümunə
M | transaction Number | unikal transaksiya nömrəsi | String | 77g1497d7d66
M | responseCode | xəta mesajının kodu | String | 0
M | response Message | xəta mesajı | String | Ok
M | filePath | faylın direktoriyası | String | 2017/07/14/5968a70c5d305.xhtml
Servisi təqdim edən tərəf: Portal
Servisin adı: “getDocNoAdapterService”
Sistemdə iştirak edən tərəflər öz sənədlərini bu servis vasitəsilə əldə edirlər.
Input
Status | Adı | İzahı | Tipi | Nümunə
M | requestNumber | sistemdə iştirak edən tərəfin identifikatoru | String | 46546dfg5465
M | compID | sistemdə iştirak edən tərəfə verilmiş şifr | String | myCompID
M | token | sorğunun unikal nömrəsi | String | 54fdfgjj34fyt66
O | genParams | əlavə parametrlər | String | susmaya gorə boş olur
M | docType | sənədin tipi | String | docType_1, docType_2
Output
Status | Adı | İzahı | Tipi | Nümunə
M | transactionNumber | unikal transaksiya nömrəsi | String | 77g1497d7d66
M | responseCode | xəta mesajının kodu | String | 0
M | responseMessage | xəta mesajı | String | Ok
M | docNo | sənədin nömrəsi | String | 1711081907
Servisi təqdim edən tərəf: Portal
Servisin adı: “getOrgListByWfStateAdapterService”
Sistemdə iştirak edən tərəflər iş axışının unikal nömrəsinə görə sənədin hansı qurum və ya qurumlara gedəcəyini bu servis vasitəsilə əldə edir. İş axışının məlumatları isə “getDocInfoAdapterService” servisi ilə əldə edilir. “sendDocİnfoAdapterService” servisi ilə sənəd və icra statuslarının göndərilməsində sənədin və ya icra statusunun hansı qurum və ya qurumlara gedəcəyini təyin etmək üçün bu servisdən istifadə olunur.
Input
Status | Adı | İzahı | Tipi | Nümunə
M | requestNumber | sistemdə iştirak edən tərəfin identifikatoru | String | 46546dfg5465
M | compID | sistemdə iştirak edən tərəfə verilmiş şifr | String | myCompID
M | token | sorğunun unikal nömrəsi | String | 54fdfgjj34fyt66
M | genParams | əlavə parametrlər | String | susmaya gorə boş olur
M | wfOid | Workflow-un ID-si | String | 135
Output
Status | Adı | İzahı | Tipi | Nümunə
M | transactionNumber | unikal transaksiya nömrəsi | String | 77g1497d7d66
M | responseCode | xəta mesajının kodu | String | 0
M | responseMessage | xəta mesajı | String | Ok
M | orgList | qurumların siyahısı | List Type: org
Servisi təqdim edən tərəf: Portal
Servisin adı: “getUsersByOrgAdapterService”
Sistemdə iştirak edən tərəflər qurumun VÖEN-nə görə, istifadəçilərin siyahısını bu servis vasitəsilə əldə edir. “sendDocİnfoAdapterService” servisi ilə sənəd və icra statuslarının göndərilməsində sənədin və ya icra statusunun qurumun hansı istifadəçi və istifadəçilərinə gedəcəyini təyin etmək üçün bu servisdən istifadə olunur.
Input
Status | Adı | İzahı | Tipi | Nümunə
M | requestNumber | sistemdə iştirak edən tərəfin identifikatoru | String | 46546dfg5465
M | compID | sistemdə iştirak edən tərəfə verilmiş şifr | String | myCompID
M | token | sorğunun unikal nömrəsi | String | 54fdfgjj34fyt66
M | genParams | əlavə parametrlər | String | susmaya gorə boş olur
M | orgId | qurumun VÖEN-i | String | 99000140891
Output
Status | Adı | İzahı | Tipi | Nümunə
M | transaction Number | sorğunun unikal transaksiya nömrəsi | String | 77g1497d7d66
M | responseCode | xəta mesajının kodu | String | 0
M | response Message | xəta mesajı | String | Ok
M | userList | qurumun istifadəçiləri | List Type: user
M | orgList | qurumların siyahısı | List Type: org
