import json
from datetime import datetime
import os

saldo = 0
transaksi_list = []
FILE_DATA = "laporan_keuangan.json"

# Muat data jika file sudah ada
def muat_data():
    global saldo, transaksi_list
    if os.path.exists(FILE_DATA):
        try:
            with open(FILE_DATA, 'r', encoding='utf-8') as file:
                data = json.load(file)
                saldo = data.get('saldo', 0)
                transaksi_list = data.get('transaksi', [])
        except:
            saldo = 0
            transaksi_list = []

# Simpan data ke file
def simpan_data():
    data = {
        'saldo': saldo,
        'transaksi': transaksi_list
    }
    with open(FILE_DATA, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def tambah_pemasukan():
    global saldo, transaksi_list
    try:
        pemasukan = float(input("Masukkan jumlah pemasukan: Rp "))
        keterangan = input("Keterangan (opsional): ") or "Pemasukan"
        
        if pemasukan > 0:
            saldo += pemasukan
            transaksi = {
                'tanggal': datetime.now().strftime("%d/%m/%Y %H:%M"),
                'jenis': 'Pemasukan',
                'keterangan': keterangan,
                'jumlah': pemasukan
            }
            transaksi_list.append(transaksi)
            simpan_data()
            print(f"✓ Pemasukan berhasil ditambahkan! Saldo sekarang: Rp {saldo:,.0f}")
        else:
            print("✗ Jumlah pemasukan harus lebih dari 0")
    except ValueError:
        print("✗ Input tidak valid. Masukkan angka yang benar!")

def tambah_pengeluaran():
    global saldo, transaksi_list
    try:
        pengeluaran = float(input("Masukkan jumlah pengeluaran: Rp "))
        keterangan = input("Keterangan (opsional): ") or "Pengeluaran"
        
        if pengeluaran > 0:
            if pengeluaran <= saldo:
                saldo -= pengeluaran
                transaksi = {
                    'tanggal': datetime.now().strftime("%d/%m/%Y %H:%M"),
                    'jenis': 'Pengeluaran',
                    'keterangan': keterangan,
                    'jumlah': pengeluaran
                }
                transaksi_list.append(transaksi)
                simpan_data()
                print(f"✓ Pengeluaran berhasil dicatat! Saldo sekarang: Rp {saldo:,.0f}")
            else:
                kekurangan = pengeluaran - saldo
                print(f"✗ Saldo tidak cukup! Kekurangan: Rp {kekurangan:,.0f}")
        else:
            print("✗ Jumlah pengeluaran harus lebih dari 0")
    except ValueError:
        print("✗ Input tidak valid. Masukkan angka yang benar!")

def lihat_saldo():
    print("\n" + "="*40)
    print("       LAPORAN KEUANGAN SAAT INI")
    print("="*40)
    print(f"Saldo Anda: Rp {saldo:,.0f}")
    if saldo > 0:
        print("Status: ✓ Anda memiliki saldo positif")
    elif saldo == 0:
        print("Status: ○ Saldo Anda kosong")
    else:
        print("Status: ✗ Anda memiliki hutang")
    print("="*40 + "\n")

def lihat_laporan():
    if not transaksi_list:
        print("\n✗ Belum ada transaksi. Mulai dengan menambah pemasukan atau pengeluaran!\n")
        return
    
    print("\n" + "="*80)
    print("                         LAPORAN KEUANGAN LENGKAP")
    print("="*80)
    
    # Hitung total pemasukan dan pengeluaran
    total_pemasukan = sum(t['jumlah'] for t in transaksi_list if t['jenis'] == 'Pemasukan')
    total_pengeluaran = sum(t['jumlah'] for t in transaksi_list if t['jenis'] == 'Pengeluaran')
    
    # Tampilkan header tabel
    print(f"{'Tanggal':<18} {'Jenis':<12} {'Keterangan':<25} {'Jumlah':>15}")
    print("-"*80)
    
    # Tampilkan setiap transaksi
    for transaksi in transaksi_list:
        jenis = transaksi['jenis']
        if jenis == 'Pemasukan':
            jumlah_display = f"+Rp {transaksi['jumlah']:,.0f}"
        else:
            jumlah_display = f"-Rp {transaksi['jumlah']:,.0f}"
        
        print(f"{transaksi['tanggal']:<18} {jenis:<12} {transaksi['keterangan']:<25} {jumlah_display:>15}")
    
    # Tampilkan ringkasan
    print("-"*80)
    print(f"{'TOTAL PEMASUKAN':<56} +Rp {total_pemasukan:>15,.0f}")
    print(f"{'TOTAL PENGELUARAN':<56} -Rp {total_pengeluaran:>15,.0f}")
    print("="*80)
    print(f"{'SALDO AKHIR':<56} Rp {saldo:>16,.0f}")
    print("="*80 + "\n")

def lihat_rekap_keuangan():
    if not transaksi_list:
        print("\n✗ Belum ada transaksi. Mulai dengan menambah pemasukan atau pengeluaran!\n")
        return
    
    # Hitung total pemasukan dan pengeluaran
    total_pemasukan = sum(t['jumlah'] for t in transaksi_list if t['jenis'] == 'Pemasukan')
    total_pengeluaran = sum(t['jumlah'] for t in transaksi_list if t['jenis'] == 'Pengeluaran')
    jumlah_transaksi = len(transaksi_list)
    
    print("\n" + "="*50)
    print("           REKAP KEUANGAN")
    print("="*50)
    print(f"Total Transaksi        : {jumlah_transaksi} transaksi")
    print("-"*50)
    print(f"Total Pemasukan        : Rp {total_pemasukan:>15,.0f}")
    print(f"Total Pengeluaran      : Rp {total_pengeluaran:>15,.0f}")
    print("="*50)
    print(f"Saldo Akhir            : Rp {saldo:>15,.0f}")
    print("="*50 + "\n")

def menu():
    print("\n=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Lihat laporan keuangan lengkap")
    print("5. Lihat rekap keuangan")
    print("6. Keluar")

muat_data()

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        lihat_laporan()
    elif pilihan == "5":
        lihat_rekap_keuangan()
    elif pilihan == "6":
        print("Terima kasih! Data Anda sudah tersimpan.")
        break
    else:
        print("Pilihan tidak valid")