Skenario uji CQ2 (Capsa Banting)
- S1..S9.ttl : data tiap skenario (pemain aktif selalu Budi, giliran selalu Giliran001)
- query_cq2.rq : Listing 2 dari artikel, tanpa perubahan
- run.py : membangun skenario, menjalankan query dengan rdflib, mencetak hasil
Catatan: skema Turtle ini disusun dari nama kelas/properti yang muncul di artikel (minimal, +- 35 triple per skenario).
Sesuaikan dengan berkas OWL asli sebelum dimuat ke Fuseki. Skenario S1 berisi 45 triple, bukan 129, karena atribut lain (jenis kartu, label, dsb.) tidak disertakan.
