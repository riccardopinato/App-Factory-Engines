# Donor & Engine intake — ondata C1, 10 dicembre 2026

**Stato: SOURCE-REFERENCE / TEST-FILES OBSERVED, NOT NEW CERTIFIED DONOR.**
Factory baseline `App-Factory-Core@24971bfc4913d4d9be399c138185fb089e30c970`; Engines `main@a6dc01a38e8532cc088ad38d7985ca9d1085e6bc`.

## Quattro percorsi indipendenti

| Corsia | Dove esiste realmente il codice | Dedup / ammissione |
| --- | --- | --- |
| C1. Drift Core canvas | ArtDrift `packages/drift_core`; GalleryDrift `pubspec.yaml` lo importa da commit `564396436d7b6d185b1bcf219ff7d00735b2b91d` | Riutilizzo cross-app già dichiarato nel sorgente, **ENG-0006** come parent crosswalk; non dichiarare E5 finché CI consumer e API/pin non sono verificati |
| C2. AlbumPager | GalleryDrift `lib/services/album_pager.dart`, `test/album_pager_test.dart` | **ENG-0016** nuova *referenza*, non nuova Golden canvas. Pagination >800 e bounding sono scenari di test presenti ma non eseguiti in questo intake |
| C3. TinyAI native bridges | AI Models `adapters/flutter/tinyai_bridge`, `tinyai_fasttext`, `tinyai_silero_vad` | **ENG-0017** nuova *referenza*, 52 modelli di cui 40 E3 Linux narrow, 1 E2 e 11 E0; **zero E4/E5**. Nessuna licenza pesi/Android implicita |
| C4. AppLab Store P2 | AppLab `scripts/p2_closure.py` e `store_operations.py` | Nessun nuovo ENG: esistono Golden Store Readiness e Release Kit; dono candidato di *processo*, non runtime. PR #256 già in corso |

## Interfacce minime di riuso

**Canvas:** `DriftCanvas<T>` rimane generico; gli artwork si gestiscono nel consumer Art, le foto locali e permessi `photo_manager` rimangono nel consumer Gallery. Il tile cap (180) è parte del contratto sottoposto a regressione, non un numero di performance certificato su dispositivo.

**Pager:** `AlbumPager<T>(readRange,pageSize)` usa `at(index)`, `prefetchNext(index,totalCount)`, `retainNear(index)`, `clear()`; la cache privata di thumbnail non diventa un global media store condiviso. Test failure/retry e limite album presenti nel repo sorgente.

**TinyAI:** selezione di un solo modello/adattatore a bisogno, SHA256 pesi, ABI/16KB, delta APK ARM64 release, licenze/transitivi e test E3/E4 distinti. Non includere automaticamente 52 modelli nelle app.

**Store:** il processo documentale AppLab non costituisce trasferimento dei diritti, Store PASS o sostituto dell'approvazione umana.

## Stop / criteri per la seconda ondata

1. Eseguire CI mirate *sul sorgente esatto* per ogni donor. Questo dossier **non** le ha eseguite e non attribuisce E3.
2. Verificare licenza/reuse originaria, dipendenze, errori, sicurezza/privacy e test contract per consumer; registrare l'evidence URL del run.
3. Promuovere a `CERTIFIED_DONOR` solo in **App-Factory-Core** dopo i gate; il Core non viene modificato in questa ondata.
4. Promozione Golden solo con processo separato, non per il semplice riuso fra ArtDrift/GalleryDrift.
5. Il pilota FFmpeg esistente è nella [PR #3](https://github.com/riccardopinato/App-Factory-Engines/pull/3): non duplicarlo, non confondere host benchmark con Android native.

La struttura dei candidati e i gate sono disponibili in [donor_candidates_2026-12-10.json](../registry/donor_candidates_2026-12-10.json). Il registry Engines conserva **tutte le voci allo stato `REFERENCE`**; non diventa proprietario di Golden, CAP o policy.
