"""Ko‘chmas mulk agentligi: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'real-estate',
 'title': 'Ko‘chmas mulk agentligi',
 'category': 'Xonadon, hovli va tijorat joylari',
 'color': '#1e4d3f',
 'hero': 'Yashashga tayyor uyni rejadan boshlab ko‘ring',
 'description': 'Toshkent bo‘ylab sotuv va ijara. Har bir obyektni o‘zimiz ko‘rib chiqamiz, hujjatlarini tekshiramiz va ko‘rishga birga boramiz.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 09:00–20:00',
 'fonts': 'family=Libre+Caslon+Display&family=Work+Sans:wght@400;500;600',
 'payments': True,
 'has_script': False,
 'labels': {'catalog': 'Obyektlar',
            'cta': 'Ko‘rishga yozilish',
            'item': 'Ko‘rishga yozilish',
            'contact': 'Ko‘rishga yozilish yoki mulk qoldirish',
            'contact_text': 'Nima qidirayotganingizni yoki sotmoqchi bo‘lgan mulkingizni yozing. Agent bir soat ichida qo‘ng‘iroq qiladi.',
            'catalog_text': 'Narxlar egasi bilan kelishilgan. Ko‘rish bepul, komissiya faqat bitim bo‘lganda.',
            'details': 'Mulk haqida',
            'submit': 'So‘rovni yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Mulkingizni sotmoqchimisiz?',
            'visit_text': 'Bepul baholab beramiz va bir hafta ichida suratga olib, e’lon qilamiz.',
            'search': 'Tuman, xonalar soni...',
            'note': ''},
 'items': [('2 xonali xonadon', '58 m², 4-qavat, ta’mirlangan, metroga 5 daqiqa.', '68 000 $', 'Sotuv', 'Chilonzor, 58 m²'),
           ('3 xonali xonadon', '82 m², yangi bino, ikki balkon.', '105 000 $', 'Sotuv', 'Yunusobod, 82 m²'),
           ('Hovli joy', '6 sotix, 5 xona, garaj va bog‘.', '210 000 $', 'Sotuv', 'Mirzo Ulug‘bek, 6 sotix'),
           ('1 xonali xonadon', 'Jihozlangan, uzoq muddatga.', '450 $ / oy', 'Ijara', 'Mirobod, 40 m²'),
           ('3 xonali xonadon', 'Oilaga, mebel va texnika bilan.', '800 $ / oy', 'Ijara', 'Yakkasaroy, 90 m²'),
           ('Ofis joyi', 'Birinchi qavat, alohida kirish.', '1 200 $ / oy', 'Tijorat', 'Shayxontohur, 70 m²')],
 'faq': [('Ko‘rish pullikmi?', 'Yo‘q. Komissiya faqat bitim bo‘lganda, oldindan kelishilgan miqdorda olinadi.'),
         ('Hujjatlarni tekshirasizmi?', 'Ha. Kadastr, egalik va qarzdorlik bo‘yicha ma’lumotni bitimdan oldin ko‘rsatamiz.'),
         ('Ipoteka bilan yordam berasizmi?', 'Banklarning shartlarini solishtirib, hujjat yig‘ishda yordam beramiz.')]}
