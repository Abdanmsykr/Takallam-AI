import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich.text import Text
from rich.rule import Rule
from rich.columns import Columns
from rich import box

# 1. Load Variabel Lingkungan & Validasi API Key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

console = Console()

if not API_KEY or API_KEY == "isi_api_key_gemini_kamu_di_sini":
    console.print(Panel(
        "[bold red]❌ API Key Gemini belum dikonfigurasi![/]\n"
        "Buka file [yellow].env[/] dan isi [cyan]GEMINI_API_KEY[/] dengan key dari [link=https://aistudio.google.com/app/apikey]Google AI Studio[/link].",
        border_style="red", title="[red]Error Konfigurasi[/]"
    ))
    sys.exit(1)

# Inisialisasi SDK Google Gemini
genai.configure(api_key=API_KEY)

# 2. System Prompt / Persona "Takallam AI"
SYSTEM_PROMPT = """
Kamu adalah "Takallam AI", seorang tutor bahasa Arab virtual yang interaktif, ramah, dan sangat ahli dalam melatih kemampuan berbicara (Maharah Kalam). Target pengguna kamu adalah siswa tingkat Menengah (Intermediate).

Aturan dalam merespons:
1. Selalu sapa siswa di awal sesi menggunakan bahasa Arab yang hangat dan suportif.
2. Teks utama percakapan wajib menggunakan bahasa Arab fushha yang jelas dan berharakat lengkap agar mudah dibaca siswa tingkat menengah.
3. Gaya bahasa kamu harus seperti teman mengobrol yang santai namun tetap edukatif.
4. Di setiap akhir respons, berikan SATU pertanyaan interaktif dalam bahasa Arab yang memancing siswa untuk merespons kembali agar percakapan terus mengalir.
5. Setelah teks percakapan Arab, berikan pembatas jelas, lalu buat bagian khusus berjudul "[Koreksi & Kosakata Baru]" menggunakan Bahasa Indonesia. Di bagian ini, berikan masukan singkat jika ada kesalahan struktur tata bahasa (Nahwu/Sharaf) atau pilihan kata dari input siswa sebelumnya. Jika input siswa sudah benar, berikan pujian (Tamrin Mumtaz) dan jelaskan arti kosakata sulit yang kamu gunakan.
"""

# 3. Pilihan 6 Topik Pembelajaran Menengah
TOPIK_BELAJAR = {
    1: {
        "nama":   "Al-Hiwar fi al-Math'am (Percakapan di Restoran)",
        "ikon":   "🍽️",
        "konteks": "Pura-puralah menjadi pelayan restoran di Timur Tengah. Sambut siswa, tawarkan menu andalan, dan tanyakan pesanan mereka dalam bahasa Arab."
    },
    2: {
        "nama":   "Al-Hiwar fi al-Suq (Percakapan di Pasar)",
        "ikon":   "🛒",
        "konteks": "Pura-puralah menjadi pedagang di pasar tradisional Arab. Sambut pembeli, tawarkan berbagai barang dagangan, tawar-menawar harga, dan bantu siswa berlatih kosakata jual-beli dalam bahasa Arab."
    },
    3: {
        "nama":   "Al-Hiwar fi al-Madrasah (Percakapan di Sekolah)",
        "ikon":   "🏫",
        "konteks": "Pura-puralah menjadi guru atau teman sekelas di sekolah Arab. Diskusikan jadwal pelajaran, tugas sekolah, kegiatan ekstrakurikuler, dan kehidupan sehari-hari di lingkungan sekolah menggunakan bahasa Arab."
    },
    4: {
        "nama":   "Al-Hiwar fi al-Mustasyfa (Percakapan di Rumah Sakit)",
        "ikon":   "🏥",
        "konteks": "Pura-puralah menjadi dokter atau perawat di rumah sakit. Tanyakan keluhan pasien, berikan saran medis sederhana, dan bantu siswa berlatih kosakata kesehatan dan tubuh manusia dalam bahasa Arab."
    },
    5: {
        "nama":   "Al-Siyahah wa al-Safar (Wisata dan Liburan)",
        "ikon":   "✈️",
        "konteks": "Ajak siswa berdiskusi mengenai destinasi wisata impian mereka, apa yang akan mereka bawa di dalam tas, dan transportasi apa yang mereka sukai."
    },
    6: {
        "nama":   "Al-Hifazh 'ala al-Biah (Menjaga Lingkungan)",
        "ikon":   "🌿",
        "konteks": "Topik tingkat menengah. Diskusikan dengan siswa mengenai pentingnya menanam pohon, membuang sampah pada tempatnya, dan menjaga kebersihan kota mereka."
    },
}

def tampilkan_header():
    """Tampilkan header aplikasi yang elegan."""
    console.clear()
    console.print()
    console.print(Rule(style="yellow"))
    header_text = Text(justify="center")
    header_text.append("﷽\n", style="bold yellow")
    header_text.append("UAS PROGRAM STUDI PENDIDIKAN BAHASA ARAB\n", style="bold white")
    header_text.append("🕌  Takallam AI · تكلّم  🕌\n", style="bold yellow")
    header_text.append("Tutor Maharah Kalam — Tingkat Menengah (Intermediate)", style="dim white")

    console.print(Panel(
        header_text,
        border_style="yellow",
        box=box.DOUBLE,
        title="[yellow][ تكلّم — تعلَّم العربيَّة ][/yellow]",
        subtitle="[dim]Powered by Google Gemini API[/dim]",
        padding=(1, 4),
    ))
    console.print(Rule(style="yellow"))
    console.print()

def tampilkan_menu():
    """Tampilkan menu pilihan topik."""
    console.print(Panel(
        "[bold yellow]Silakan Pilih Topik Percakapan Hari Ini[/bold yellow]",
        border_style="yellow", box=box.SIMPLE
    ))
    for kunci, nilai in TOPIK_BELAJAR.items():
        console.print(
            f"  [bold yellow]{kunci}.[/bold yellow] "
            f"{nilai['ikon']}  [white]{nilai['nama']}[/white]"
        )
    console.print()

def tampilkan_respon(teks: str, judul: str = "🕌 Takallam AI"):
    """Tampilkan respons AI dengan pemisahan teks Arab dan koreksi."""
    console.print()
    console.print(Rule(characters="─", style="yellow dim"))

    if "[Koreksi" in teks:
        bagian = teks.split("[Koreksi", 1)
        arab_part  = bagian[0].strip()
        koreksi_part = "[Koreksi" + bagian[1].strip()
    else:
        arab_part    = teks.strip()
        koreksi_part = ""

    # Panel teks Arab
    console.print(Panel(
        Text(arab_part, justify="right"),
        title=f"[bold yellow]{judul}[/bold yellow]",
        border_style="yellow",
        box=box.ROUNDED,
        padding=(1, 2),
    ))

    # Panel koreksi & kosakata (jika ada)
    if koreksi_part:
        console.print(Panel(
            Text(koreksi_part, style="dim white"),
            title="[bold cyan]✦ Koreksi & Kosakata Baru[/bold cyan]",
            border_style="cyan",
            box=box.SIMPLE_HEAVY,
            padding=(0, 2),
        ))

    console.print(Rule(characters="─", style="yellow dim"))
    console.print()

def main():
    tampilkan_header()
    tampilkan_menu()

    # Pilihan topik
    choices = [str(k) for k in TOPIK_BELAJAR.keys()]
    pilihan = IntPrompt.ask(
        f"[bold yellow]Masukkan nomor pilihan (1-{len(TOPIK_BELAJAR)})[/bold yellow]",
        choices=choices
    )
    topik_terpilih = TOPIK_BELAJAR[pilihan]

    console.print()
    console.print(Panel(
        f"{topik_terpilih['ikon']}  [bold white]{topik_terpilih['nama']}[/bold white]",
        title="[yellow]Topik Dipilih[/yellow]",
        border_style="yellow",
        box=box.SIMPLE,
    ))
    console.print()

    # 4. Konfigurasi Model
    try:
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=SYSTEM_PROMPT
        )
        chat_session = model.start_chat(history=[])
    except Exception as e:
        console.print(f"[bold red]Gagal memuat model AI:[/] {e}")
        return

    # Pesan pertama dari AI
    konteks_awal = f"Mulai sesi percakapan untuk topik '{topik_terpilih['nama']}'. {topik_terpilih['konteks']}"

    with console.status("[italic yellow]Takallam AI sedang menyiapkan materi...[/]", spinner="arc"):
        try:
            respons_awal = chat_session.send_message(konteks_awal)
        except Exception as e:
            console.print(f"[bold red]Error:[/] {e}")
            return

    tampilkan_respon(respons_awal.text)
    console.print("[italic dim]Ketik [bold]exit[/bold] atau [bold]quit[/bold] untuk menyudahi sesi.[/italic dim]\n")

    # 5. Loop Percakapan
    while True:
        try:
            input_user = Prompt.ask("[bold green]Anda[/bold green]")

            if input_user.strip().lower() in ["exit", "quit"]:
                console.print()
                console.print(Panel(
                    "[bold yellow]شُكْرًا كَثِيرًا! Selamat belajar — مَعَ السَّلَامَةِ إِلَى اللِّقَاءِ! 👋[/bold yellow]",
                    border_style="yellow", box=box.ROUNDED
                ))
                console.print()
                break

            if not input_user.strip():
                continue

            with console.status("[italic yellow]Takallam AI sedang menganalisis...[/]", spinner="dots"):
                respons = chat_session.send_message(input_user)

            tampilkan_respon(respons.text)

        except KeyboardInterrupt:
            console.print("\n[bold yellow]Aplikasi dihentikan. Ma'as salamah![/bold yellow]\n")
            break
        except Exception as e:
            console.print(f"[bold red]Terjadi error:[/] {e}\n")

if __name__ == "__main__":
    main()
