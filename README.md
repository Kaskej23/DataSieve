# DataSieve

**A simple desktop application for searching and extracting matching rows from CSV, Excel and LibreOffice Calc files.**

DataSieve helps you find specific information in large spreadsheets and export matching rows into a separate file. Your original file is never modified or deleted.

**Developer: kaskej**

---

# English

## Features

- Search CSV, Excel (`.xlsx`, `.xls`) and LibreOffice Calc (`.ods`) files.
- Search for one or multiple keywords or phrases.
- **OR search:** Keep rows containing at least one keyword.
- **AND search:** Keep rows containing all keywords.
- Case-insensitive search by default, with an optional case-sensitive setting.
- Search all columns or specify selected columns.
- Preview matching and non-matching row counts before exporting.
- Export matching rows into a new file.
- Original source files are never overwritten or modified.

## Supported file formats

| Input format | Output format |
|---|---|
| CSV | CSV |
| XLSX | XLSX |
| XLS | XLSX |
| ODS | XLSX |

For Excel workbooks, each sheet is searched separately. Matching rows are exported to corresponding output sheets.

## Installation and use on macOS

### Requirements

- Python 3.12
- Tkinter
- Dependencies listed in `requirements.txt`

### Run the application

Download or clone the repository, open Terminal in the project directory and run:

```bash
chmod +x Run_DataSieve.command
./Run_DataSieve.command
```

The launcher creates the virtual environment if necessary, installs the required packages and starts DataSieve.

### How to use

1. Open DataSieve.
2. Select a CSV, Excel or ODS file.
3. Enter the keywords you want to find.
4. Choose OR or AND matching.
5. Select whether to search all columns or specific columns.
6. Preview the matching rows.
7. Export the matching rows to a new file.

## Original-file protection

**Your original source file is never changed, overwritten or deleted.**

DataSieve creates a separate output file containing the matching rows. Existing files are not overwritten.

## Build a standalone macOS application

Install PyInstaller:

```bash
python -m pip install pyinstaller
```

Build the application:

```bash
pyinstaller --noconfirm --clean --windowed --name "DataSieve" datasieve.py
```

The application bundle is created in:

```text
dist/DataSieve.app
```

## Windows and Linux

PyInstaller builds applications for the operating system on which it runs. Windows and Linux builds must therefore be created on their respective operating systems.

## Limitations

- Cell values and worksheet names are preserved.
- Advanced formatting, macros, formulas, charts and pivot tables are not preserved.
- XLS and ODS files are exported as XLSX.

---

# Türkçe

**CSV, Excel ve LibreOffice Calc dosyalarında arama yapmak ve eşleşen satırları ayıklamak için geliştirilmiş masaüstü uygulaması.**

DataSieve, büyük tablolarda belirli kelimeleri veya ifadeleri bulmanızı ve eşleşen satırları ayrı bir dosyaya aktarmanızı sağlar. Orijinal dosyanız hiçbir zaman değiştirilmez veya silinmez.

**Geliştirici: kaskej**

## Özellikler

- CSV, Excel (`.xlsx`, `.xls`) ve LibreOffice Calc (`.ods`) dosyalarını destekler.
- Bir veya birden fazla kelime ya da ifade ile arama yapar.
- **OR araması:** En az bir arama kelimesini içeren satırları seçer.
- **AND araması:** Bütün arama kelimelerini içeren satırları seçer.
- Varsayılan olarak büyük/küçük harfe duyarsız arama yapar.
- İsteğe bağlı olarak büyük/küçük harfe duyarlı arama yapılabilir.
- Tüm sütunlarda veya belirtilen sütunlarda arama yapılabilir.
- Dışa aktarmadan önce eşleşen ve eşleşmeyen satırların sayısını gösterir.
- Eşleşen satırları yeni bir dosyaya aktarır.
- Orijinal kaynak dosyayı değiştirmez veya üzerine yazmaz.

## Desteklenen dosya formatları

| Girdi formatı | Çıktı formatı |
|---|---|
| CSV | CSV |
| XLSX | XLSX |
| XLS | XLSX |
| ODS | XLSX |

Excel çalışma kitaplarında her sayfa ayrı ayrı taranır. Eşleşen satırlar ilgili çıktı sayfalarına aktarılır.

## macOS kurulumu ve çalıştırma

### Gereksinimler

- Python 3.12
- Tkinter
- `requirements.txt` dosyasında belirtilen paketler

### Uygulamayı çalıştırma

Depoyu indirin veya klonlayın. Terminal üzerinden proje klasörüne gidin ve aşağıdaki komutları çalıştırın:

```bash
chmod +x Run_DataSieve.command
./Run_DataSieve.command
```

Başlatıcı gerekli sanal ortamı oluşturur, paketleri yükler ve DataSieve uygulamasını başlatır.

### Kullanım

1. DataSieve uygulamasını açın.
2. Bir CSV, Excel veya ODS dosyası seçin.
3. Aramak istediğiniz kelimeleri girin.
4. OR veya AND eşleştirme yöntemini seçin.
5. Tüm sütunlarda veya belirli sütunlarda arama yapmayı belirleyin.
6. Eşleşen satırları önizleyin.
7. Eşleşen satırları yeni bir dosyaya aktarın.

## Orijinal dosyanın korunması

**Orijinal kaynak dosyanız hiçbir zaman değiştirilmez, üzerine yazılmaz veya silinmez.**

DataSieve, eşleşen satırları içeren ayrı bir çıktı dosyası oluşturur. Mevcut dosyaların üzerine yazılmaz.

## macOS için bağımsız uygulama oluşturma

Önce PyInstaller paketini yükleyin:

```bash
python -m pip install pyinstaller
```

Uygulamayı oluşturun:

```bash
pyinstaller --noconfirm --clean --windowed --name "DataSieve" datasieve.py
```

Uygulama şu klasörde oluşturulur:

```text
dist/DataSieve.app
```

## Windows ve Linux

PyInstaller, uygulamayı çalıştırıldığı işletim sistemi için oluşturur. Bu nedenle Windows ve Linux sürümleri kendi işletim sistemlerinde oluşturulmalıdır.

## Sınırlamalar

- Hücre değerleri ve çalışma sayfası adları korunur.
- Gelişmiş biçimlendirme, makrolar, formüller, grafikler ve pivot tablolar korunmaz.
- XLS ve ODS dosyaları XLSX formatında dışa aktarılır.

---

**DataSieve — by kaskej**
