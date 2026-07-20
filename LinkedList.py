#   Created by Elshad Karimov on 17/05/2020.
#   Copyright © 2020 AppMillers. All rights reserved.

from random import randint # Mengimpor fungsi randint untuk menghasilkan angka acak dalam rentang tertentu                           
class Node: # Membuat kelas Node untuk merepresentasikan setiap elemen dalam linked list 
    def __init__(self, value=None): # Konstruktor untuk inisialisasi nilai dan pointer next serta prev  
        self.value = value # Menyimpan nilai dari node 
        self.next = None # Pointer untuk menunjuk ke node berikutnya dalam linked list
        self.prev = None # Pointer untuk menunjuk ke node sebelumnya dalam linked list (untuk doubly linked list)
    
    def __str__(self): # Metode untuk mengembalikan representasi string dari nilai node 
        return str(self.value) # Mengembalikan nilai node sebagai string untuk memudahkan pencetakan 

class LinkedList: # Membuat kelas LinkedList untuk merepresentasikan struktur data linked list 
    def __init__(self, values = None): # Konstruktor untuk inisialisasi head dan tail serta mengisi linked list dengan nilai awal jika diberikan 
        self.head = None # Pointer untuk menunjuk ke node pertama dalam linked list 
        self.tail = None # Pointer untuk menunjuk ke node terakhir dalam linked list

    def __iter__(self): # Metode untuk membuat linked list dapat diiterasi menggunakan loop for atau fungsi lainnya yang membutuhkan iterable
        curNode = self.head # Memulai iterasi dari node pertama (head) 
        while curNode: # Selama masih ada node yang dapat diiterasi (curNode tidak None) 
            yield curNode # Menghasilkan node saat ini untuk iterasi 
            curNode = curNode.next # Melanjutkan iterasi ke node berikutnya dalam linked list 
    
    def __str__(self): # Metode untuk mengembalikan representasi string dari seluruh linked list
        values = [str(x.value) for x in self] # Membuat daftar nilai dari setiap node dalam linked list dengan mengiterasi melalui linked list 
        return ' -> '.join(values) # Menggabungkan nilai-nilai dalam daftar menjadi satu string dengan pemisah ' -> ' untuk memudahkan pencetakan seluruh linked list 
    
    def __len__(self): # Metode untuk menghitung jumlah node dalam linked list 
        result = 0 # Variabel untuk menyimpan jumlah node yang dihitung 
        node = self.head # Memulai perhitungan dari node pertama (head) 
        while node: # Selama masih ada node yang dapat dihitung (node tidak None)
            result += 1 # Menambahkan 1 ke hasil perhitungan untuk setiap node yang ditemukan 
            node = node.next # Melanjutkan perhitungan ke node berikutnya dalam linked list 
        return result # Mengembalikan jumlah total node yang ditemukan dalam linked list sebagai hasil dari metode __len__
    
    def add(self, value): # Metode untuk menambahkan node baru dengan nilai tertentu ke akhir linked list 
        if self.head is None: # Jika linked list masih kosong (head belum diinisialisasi) 
            newNode = Node(value) # Membuat node baru dengan nilai yang diberikan 
            self.head = newNode # Menetapkan node baru sebagai head (node pertama) dalam linked list 
            self.tail = newNode # Menetapkan node baru sebagai tail (node terakhir) dalam linked list karena ini adalah satu-satunya node yang ada 
        else: # Jika linked list sudah memiliki node (head sudah diinisialisasi)
            self.tail.next = Node(value) # Menambahkan node baru dengan nilai yang diberikan sebagai node berikutnya dari tail saat ini (node terakhir) dalam linked list 
            self.tail = self.tail.next # Memperbarui tail untuk menunjuk ke node baru yang baru saja ditambahkan sebagai node terakhir dalam linked list 
        return self.tail # Mengembalikan node baru yang baru saja ditambahkan sebagai hasil dari metode add() untuk memungkinkan chaining atau penggunaan lebih lanjut jika diperlukan 
    
    def generate(self, n, min_value, max_value): # Metode untuk menghasilkan linked list dengan n node yang memiliki nilai acak dalam rentang tertentu (min_value hingga max_value) 
        self.head = None # Menginisialisasi ulang head menjadi None untuk memastikan linked list kosong sebelum menghasilkan node baru 
        self.tail = None # Menginisialisasi ulang tail menjadi None untuk memastikan linked list kosong sebelum menghasilkan node baru 
        for i in range(n): # Melakukan iterasi sebanyak n kali untuk menghasilkan n node baru dalam linked list 
            from random import randint # Mengimpor fungsi randint untuk menghasilkan angka acak dalam rentang tertentu 
            self.add(randint(min_value,max_value)) # Menambahkan node baru dengan nilai acak yang dihasilkan oleh fungsi randint ke akhir linked list menggunakan metode add() 
        return self # Mengembalikan linked list yang telah dihasilkan sebagai hasil dari metode generate() untuk memungkinkan chaining atau penggunaan lebih lanjut jika diperlukan 
    
customLL = LinkedList() # Membuat instance baru dari kelas LinkedList untuk digunakan dalam contoh penggunaan metode generate() dan pencetakan linked list yang dihasilkan
customLL.generate(10, 0, 99) # Menghasilkan linked list dengan 10 node yang memiliki nilai acak antara 0 dan 99 menggunakan metode generate() pada instance customLL dari kelas LinkedList
print(customLL) # Mencetak representasi string dari linked list yang telah dihasilkan menggunakan metode __str__() pada instance customLL dari kelas LinkedList untuk menampilkan seluruh isi linked list yang dihasilkan 
print(len(customLL)) # Mencetak jumlah node dalam linked list yang telah dihasilkan menggunakan metode __len__() pada instance customLL dari kelas LinkedList untuk menampilkan jumlah total node yang ada dalam linked list yang dihasilkan 