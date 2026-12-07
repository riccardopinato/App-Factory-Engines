# External engine screening — Wave 1 (2026-12-07)

**Status:** SOURCE-DOCUMENTATION REVIEW ONLY. This is not a full pinned-source licensing audit, vendor certification or consumer implementation.

| ENG ID | Engine | Functional role | Upstream license indicated by source | Main adoption gate |
|---|---|---|---|---|
| ENG-0011 | MuPDF | PDF render/text/process | AGPL or paid commercial license | Closed-source distribution legal decision; compare PDFium/Android PdfRenderer |
| ENG-0012 | libvips | demand-driven image conversion/resize | LGPL-2.1-or-later | Native binaries/codec chain and APK impact |
| ENG-0013 | whisper.cpp | local speech recognition | MIT (runtime code) | Model weights separately licensed, CPU/RAM limits, native build |
| ENG-0014 | ONNX Runtime | execution runtime for local models | Check current project and provider licenses at pinned SHA | Per-model operators/provider binary footprint |
| ENG-0015 | ExifTool | read/write EXIF/XMP/IPTC metadata | Perl Artistic/GPL dual alternatives | Perl deployment in mobile, safe metadata rewriting |

## Primary sources used for initial research

- MuPDF repo: https://github.com/ArtifexSoftware/mupdf and license: https://mupdf.readthedocs.io/en/1.27.1/license.html
- libvips: https://github.com/libvips/libvips and https://www.libvips.org/
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- ONNX Runtime mobile: https://onnxruntime.ai/docs/tutorials/mobile/
- ExifTool: https://github.com/exiftool/exiftool and https://exiftool.sourceforge.net/

## Scope controls

- No upstream commit SHA pinned yet: these entries are **REFERENCE** only (E0), not E1 certified sources.
- No third-party code or model weights mirrored into the Factory repository.
- Product associations are **hypotheses**, not feature admission or application modification.
- Do not interpret 'MIT' on an inference runtime as an authorization for bundled third-party model weights or datasets.
- Do not treat FFmpeg, ExifTool or MuPDF as Tiny AI. ffmpeg/libvips/ExifTool are deterministic processing tools; whisper.cpp is a model-specific inference implementation; ONNX Runtime is a general inference runtime.
- For commercial Android apps, check both upstream licenses *and* licenses of build-time codecs, plugins, linked providers and model weights.

## Recommendation

1. **Fastest consumer-neutral technical spike:** benchmark Android native media inspection/thumbnail vs FFmpeg, using test media in an isolated harness, before any app adoption.
2. **Next useful independent spike:** image resizing/compression with libvips against Android image APIs or Flutter-native alternatives, recording APK/AAB size and peak RAM.
3. **Legal hold:** MuPDF app embedding until AGPL compliance/commercial licensing path is decided.
4. **AI hold:** Whisper.cpp/ONNX requires a separately approved model, quantization and download strategy.
5. **Compatibility hold:** ExifTool Perl distribution on Android may be counterproductive; compare native metadata APIs first.
