"""
Convert presentation.pdf → presentation.pptx
Setiap halaman PDF dirender sebagai gambar dan dimasukkan ke slide PowerPoint.
Jalankan: python pdf_to_pptx.py

Requirements:
    pip install pdf2image python-pptx pillow
    + Poppler for Windows: https://github.com/oschwartz10612/poppler-windows/releases
      Extract ke C:\poppler, lalu tambah C:\poppler\Library\bin ke PATH
      ATAU letakkan poppler di folder yang sama dengan script ini.
"""

import os
import sys

def convert_pdf_to_pptx(pdf_path: str, pptx_path: str, dpi: int = 180):
    try:
        from pdf2image import convert_from_path
    except ImportError:
        print("ERROR: Install dependencies dulu:\n  pip install pdf2image python-pptx pillow")
        sys.exit(1)

    try:
        from pptx import Presentation
        from pptx.util import Inches, Pt
    except ImportError:
        print("ERROR: Install dependencies dulu:\n  pip install python-pptx")
        sys.exit(1)

    # --- Cari Poppler secara otomatis ---
    poppler_path = None
    poppler_candidates = [
        r"C:\poppler\Library\bin",
        r"C:\poppler\bin",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "poppler", "Library", "bin"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "poppler", "bin"),
    ]
    for candidate in poppler_candidates:
        if os.path.isdir(candidate):
            poppler_path = candidate
            print(f"  Poppler ditemukan di: {poppler_path}")
            break

    print(f"📄 Membaca PDF: {pdf_path}")
    try:
        images = convert_from_path(
            pdf_path,
            dpi=dpi,
            poppler_path=poppler_path,
        )
    except Exception as e:
        print(f"\n❌ Gagal convert PDF ke gambar: {e}")
        print("\n🔧 Kemungkinan masalah: Poppler belum terinstall.")
        print("   Download: https://github.com/oschwartz10612/poppler-windows/releases")
        print("   Extract ke C:\\poppler, lalu masukkan C:\\poppler\\Library\\bin ke PATH.")
        sys.exit(1)

    total_pages = len(images)
    print(f"   Total halaman: {total_pages}")

    # --- Buat presentasi 16:9 ---
    prs = Presentation()
    prs.slide_width  = Inches(13.333)   # 16:9 widescreen
    prs.slide_height = Inches(7.5)

    slide_width_px  = prs.slide_width
    slide_height_px = prs.slide_height

    tmp_dir = os.path.join(os.path.dirname(os.path.abspath(pdf_path)), "_tmp_slides")
    os.makedirs(tmp_dir, exist_ok=True)

    blank_layout = prs.slide_layouts[6]  # completely blank

    for i, img in enumerate(images):
        slide_num = i + 1
        print(f"  ▸ Slide {slide_num}/{total_pages}", end="\r")

        # Simpan gambar sementara
        img_path = os.path.join(tmp_dir, f"slide_{slide_num:03d}.png")
        img.save(img_path, "PNG")

        slide = prs.slides.add_slide(blank_layout)
        slide.shapes.add_picture(
            img_path,
            left=0, top=0,
            width=slide_width_px,
            height=slide_height_px,
        )

    print(f"\n💾 Menyimpan PPTX ke: {pptx_path}")
    prs.save(pptx_path)

    # Bersihkan file sementara
    import shutil
    shutil.rmtree(tmp_dir, ignore_errors=True)

    print(f"\n✅ Selesai! File tersimpan: {pptx_path}")
    print(f"   Total slide: {total_pages}")


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_path  = os.path.join(script_dir, "presentation.pdf")
    pptx_path = os.path.join(script_dir, "presentation.pptx")

    if not os.path.exists(pdf_path):
        print(f"❌ File tidak ditemukan: {pdf_path}")
        print("   Pastikan presentation.pdf sudah dikompile lebih dulu.")
        sys.exit(1)

    convert_pdf_to_pptx(pdf_path, pptx_path)
