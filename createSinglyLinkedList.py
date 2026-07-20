#   Created by Elshad Karimov on 27/04/2020.
#   Copyright © 2020 AppMillers. All rights reserved.

class Node: # Menggunakan class Node untuk membuat node pada linked list yang memiliki dua atribut, yaitu value untuk menyimpan data dan next untuk menyimpan referensi ke node berikutnya.
    def __init__(self, value=None): # Konstruktor untuk inisialisasi node dengan nilai yang diberikan dan next diatur ke None secara default.
        self.value = value # Menyimpan nilai yang diberikan saat membuat node baru. 
        self.next = None # Menginisialisasi atribut next dengan None, yang berarti node ini tidak memiliki referensi ke node berikutnya pada saat dibuat.

class SLinkedList: # Menggunakan class SLinkedList untuk membuat linked list dengan atribut head dan tail.
    def __init__(self): # Konstruktor untuk inisialisasi linked list dengan head dan tail diatur ke None, yang berarti linked list ini kosong saat dibuat.
        self.head = None # Menginisialisasi atribut head dengan None, yang berarti linked list ini tidak memiliki node pertama (head) pada saat dibuat.
        self.tail = None # Menginisialisasi atribut tail dengan None, yang berarti linked list ini tidak memiliki node terakhir (tail) pada saat dibuat.
    def __iter__(self): # Metode iterasi untuk memungkinkan iterasi melalui linked list menggunakan generator. Ini memungkinkan kita untuk menggunakan sintaks seperti [node.value for node in singlyLinkedList] untuk mendapatkan daftar nilai dari semua node dalam linked list.
        node = self.head # Memulai iterasi dari node pertama (head) dalam linked list. 
        while node: # Selama masih ada node yang valid (node tidak None), lakukan iterasi. 
            yield node # Menghasilkan node saat ini dalam iterasi, memungkinkan kita untuk mengakses nilai node tersebut di luar metode ini.
            node = node.next # Melanjutkan iterasi ke node berikutnya dengan mengakses atribut next dari node saat ini. Ini akan terus dilakukan hingga mencapai akhir linked list (node menjadi None).
    # insert in Linked List
    def insertSLL(self, value, location): # Metode untuk menyisipkan node baru ke dalam linked list pada lokasi tertentu. Parameter value adalah nilai yang akan disimpan dalam node baru, dan location menentukan di mana node baru akan disisipkan (0 untuk awal, 1 untuk akhir, atau posisi tertentu).
        newNode = Node(value) # Membuat node baru dengan nilai yang diberikan menggunakan class Node. Ini akan menjadi node yang akan disisipkan ke dalam linked list.
        if self.head is None: # Memeriksa apakah linked list saat ini kosong (head adalah None). Jika ya, maka node baru akan menjadi node pertama (head) dan node terakhir (tail) dalam linked list.
            self.head = newNode # Menetapkan node baru sebagai head dari linked list, karena linked list saat ini kosong.
            self.tail = newNode # Menetapkan node baru sebagai tail dari linked list, karena linked list saat ini kosong dan node baru adalah satu-satunya node dalam linked list.
        else: # Jika linked list tidak kosong, maka kita perlu menentukan di mana node baru akan disisipkan berdasarkan nilai location yang diberikan. Ada tiga kemungkinan lokasi untuk menyisipkan node baru: di awal (location = 0), di akhir (location = 1), atau di posisi tertentu (location > 1).
            if location == 0: # Jika lokasi yang diberikan adalah 0, maka node baru akan disisipkan di awal linked list. Node baru akan menjadi head baru, dan next dari node baru akan menunjuk ke head lama.
                newNode.next = self.head # Menetapkan next dari node baru untuk menunjuk ke head saat ini, sehingga node baru akan menjadi node pertama dalam linked list.
                self.head = newNode # Menetapkan node baru sebagai head dari linked list, karena node baru sekarang menjadi node pertama dalam linked list.
            elif location == 1: # Jika lokasi yang diberikan adalah 1, maka node baru akan disisipkan di akhir linked list. Node baru akan menjadi tail baru, dan next dari tail lama akan menunjuk ke node baru.
                newNode.next = None # Menetapkan next dari node baru ke None, karena node baru akan menjadi node terakhir dalam linked list.
                self.tail.next = newNode # Menetapkan next dari tail saat ini untuk menunjuk ke node baru, sehingga node baru akan menjadi node terakhir dalam linked list.
                self.tail = newNode # Menetapkan node baru sebagai tail dari linked list, karena node baru sekarang menjadi node terakhir dalam linked list.
            else: # Jika lokasi yang diberikan adalah selain 0 atau 1, maka node baru akan disisipkan di posisi tertentu dalam linked list. Kita perlu menavigasi ke posisi tersebut untuk menyisipkan node baru.
                tempNode = self.head # Jika lokasi yang diberikan adalah selain 0 atau 1, maka node baru akan disisipkan di posisi tertentu dalam linked list. Kita perlu menavigasi ke posisi tersebut untuk menyisipkan node baru.
                index = 0 # Menginisialisasi indeks untuk melacak posisi saat menavigasi melalui linked list. Kita akan menggunakan indeks ini untuk menentukan kapan kita mencapai lokasi yang diinginkan untuk menyisipkan node baru.
                while index < location - 1: # Melakukan iterasi melalui linked list hingga mencapai posisi sebelum lokasi yang diinginkan (location - 1). Ini karena kita ingin menyisipkan node baru setelah node pada posisi location - 1.
                    tempNode = tempNode.next # Melanjutkan iterasi ke node berikutnya dengan mengakses atribut next dari tempNode saat ini. Ini akan terus dilakukan hingga mencapai posisi yang diinginkan untuk menyisipkan node baru.
                    index += 1 # Meningkatkan indeks setelah setiap iterasi untuk melacak posisi saat menavigasi melalui linked list.
                nextNode = tempNode.next # Setelah mencapai posisi yang diinginkan, kita menyimpan referensi ke node berikutnya (nextNode) yang saat ini berada di posisi location. Ini akan digunakan untuk menyisipkan node baru di antara tempNode dan nextNode.
                tempNode.next = newNode # Menetapkan next dari tempNode untuk menunjuk ke node baru, sehingga node baru akan disisipkan setelah tempNode dalam linked list.
                newNode.next = nextNode # Menetapkan next dari node baru untuk menunjuk ke nextNode, sehingga node baru akan disisipkan di antara tempNode dan nextNode dalam linked list. Ini menyelesaikan proses penyisipan node baru di posisi yang diinginkan dalam linked list.

    # Traverse Singly Linked List
    
    def traverseList(self): # Metode untuk menelusuri linked list dan mencetak nilai dari setiap node. Ini akan dimulai dari head dan terus mengikuti referensi next hingga mencapai akhir linked list (node menjadi None).
        if self.head is None: # Memeriksa apakah linked list saat ini kosong (head adalah None). Jika ya, maka tidak ada node untuk ditelusuri, dan kita dapat mencetak pesan yang sesuai.
            print("The Singly Linked List does not exist") # Mencetak pesan yang menunjukkan bahwa linked list tidak ada atau kosong, karena head adalah None.
        else: # Jika linked list tidak kosong, maka kita dapat melanjutkan untuk menelusuri linked list dan mencetak nilai dari setiap node.
            node = self.head # Memulai penelusuran dari node pertama (head) dalam linked list. Kita akan menggunakan variabel node untuk melacak posisi saat menelusuri linked list.
            while node is not None: # Melakukan iterasi melalui linked list selama masih ada node yang valid (node tidak None). Ini akan terus dilakukan hingga mencapai akhir linked list.
                print(node.value) # Mencetak nilai dari node saat ini dalam iterasi. Ini akan mencetak nilai dari setiap node dalam linked list satu per satu.
                node = node.next # Melanjutkan iterasi ke node berikutnya dengan mengakses atribut next dari node saat ini. Ini akan terus dilakukan hingga mencapai akhir linked list (node menjadi None).

 # Search for a node in Singly Linked List
    def searchSLL(self, nodeValue): # Metode untuk mencari node dengan nilai tertentu dalam linked list. Parameter nodeValue adalah nilai yang ingin kita cari dalam linked list. Metode ini akan menelusuri linked list dan mengembalikan nilai node jika ditemukan, atau pesan yang sesuai jika tidak ditemukan.
        if self.head is None: # Memeriksa apakah linked list saat ini kosong (head adalah None). Jika ya, maka tidak ada node untuk dicari, dan kita dapat mencetak pesan yang sesuai.
            print("The Singly Linked List does not exist") # Mencetak pesan yang menunjukkan bahwa linked list tidak ada atau kosong, karena head adalah None. Ini berarti kita tidak dapat mencari node dalam linked list yang tidak ada.
        else: # Jika linked list tidak kosong, maka kita dapat melanjutkan untuk mencari node dalam linked list.
            node = self.head # Memulai pencarian dari node pertama (head) dalam linked list. Kita akan menggunakan variabel node untuk melacak posisi saat menelusuri linked list untuk mencari nilai yang diinginkan.
            while node is not None: # Melakukan iterasi melalui linked list selama masih ada node yang valid (node tidak None). Ini akan terus dilakukan hingga mencapai akhir linked list.
                if node.value == nodeValue: # Memeriksa apakah nilai dari node saat ini sama dengan nilai yang kita cari (nodeValue). Jika ya, maka kita telah menemukan node yang kita cari.
                    return node.value # Mengembalikan nilai dari node yang ditemukan. Ini akan mengakhiri metode dan memberikan hasil pencarian kepada pemanggil.
                node = node.next # Melanjutkan iterasi ke node berikutnya dengan mengakses atribut next dari node saat ini. Ini akan terus dilakukan hingga mencapai akhir linked list (node menjadi None).
            return "The node does not exist in this SLL" # Jika iterasi selesai dan kita tidak menemukan node dengan nilai yang diinginkan, maka kita mengembalikan pesan yang menunjukkan bahwa node tersebut tidak ada dalam linked list. Ini berarti pencarian telah selesai tanpa menemukan node yang sesuai.
    # Delete a node from Singly Linked List
    def deleteNode(self, location): # Metode untuk menghapus node dari linked list berdasarkan lokasi tertentu. Parameter location menentukan node mana yang akan dihapus (0 untuk awal, 1 untuk akhir, atau posisi tertentu). Metode ini akan menyesuaikan referensi next dari node yang relevan untuk menghapus node yang diinginkan dari linked list.
        if self.head is None: # Memeriksa apakah linked list saat ini kosong (head adalah None). Jika ya, maka tidak ada node untuk dihapus, dan kita dapat mencetak pesan yang sesuai.
            return "The Singly Linked List does not exist" # Mengembalikan pesan yang menunjukkan bahwa linked list tidak ada atau kosong, karena head adalah None. Ini berarti kita tidak dapat menghapus node dari linked list yang tidak ada.
        else: # Jika linked list tidak kosong, maka kita dapat melanjutkan untuk menghapus node dari linked list berdasarkan lokasi yang diberikan.
            if location == 0: # Jika lokasi yang diberikan adalah 0, maka kita akan menghapus node pertama (head) dari linked list. Kita perlu menyesuaikan head untuk menunjuk ke node berikutnya setelah head saat ini.
                if self.head == self.tail: # Memeriksa apakah head dan tail adalah node yang sama, yang berarti linked list hanya memiliki satu node. Jika ya, maka setelah menghapus node tersebut, linked list akan menjadi kosong.
                    self.head = None # Menetapkan head ke None, karena kita akan menghapus node pertama (head) dari linked list. Jika head dan tail adalah node yang sama, maka setelah menghapus node tersebut, linked list akan menjadi kosong, sehingga kita juga perlu menetapkan tail ke None.
                    self.tail = None # Menetapkan tail ke None, karena kita akan menghapus node pertama (head) dari linked list. Jika head dan tail adalah node yang sama, maka setelah menghapus node tersebut, linked list akan menjadi kosong, sehingga kita juga perlu menetapkan head ke None.
                else: # Jika head dan tail adalah node yang berbeda, maka kita hanya perlu menyesuaikan head untuk menunjuk ke node berikutnya setelah head saat ini, tanpa perlu mengubah tail.
                    self.head = self.head.next # Menetapkan head untuk menunjuk ke node berikutnya setelah head saat ini, sehingga node pertama (head) yang lama akan dihapus dari linked list. Tail tetap tidak berubah karena kita hanya menghapus node pertama (head) dan tidak mempengaruhi node terakhir (tail).
            elif location == 1: # Jika lokasi yang diberikan adalah 1, maka kita akan menghapus node terakhir (tail) dari linked list. Kita perlu menyesuaikan tail untuk menunjuk ke node sebelumnya sebelum tail saat ini, dan juga menyesuaikan next dari node sebelumnya untuk menunjuk ke None.
                if self.head == self.tail: # Memeriksa apakah head dan tail adalah node yang sama, yang berarti linked list hanya memiliki satu node. Jika ya, maka setelah menghapus node tersebut, linked list akan menjadi kosong.
                    self.head = None # Menetapkan head ke None, karena kita akan menghapus node terakhir (tail) dari linked list. Jika head dan tail adalah node yang sama, maka setelah menghapus node tersebut, linked list akan menjadi kosong, sehingga kita juga perlu menetapkan tail ke None.
                    self.tail = None # Menetapkan tail ke None, karena kita akan menghapus node terakhir (tail) dari linked list. Jika head dan tail adalah node yang sama, maka setelah menghapus node tersebut, linked list akan menjadi kosong, sehingga kita juga perlu menetapkan head ke None.
                else: # Jika head dan tail adalah node yang berbeda, maka kita hanya perlu menyesuaikan tail untuk menunjuk ke node sebelumnya sebelum tail saat ini, dan juga menyesuaikan next dari node sebelumnya untuk menunjuk ke None.
                    node = self.head # Memulai iterasi dari node pertama (head) dalam linked list untuk mencari node sebelum tail saat ini. Kita akan menggunakan variabel node untuk melacak posisi saat menavigasi melalui linked list.
                    while node is not None: # Melakukan iterasi melalui linked list selama masih ada node yang valid (node tidak None). Ini akan terus dilakukan hingga mencapai akhir linked list.
                        if node.next == self.tail: # Memeriksa apakah next dari node saat ini adalah tail saat ini, yang berarti kita telah menemukan node sebelum tail. Jika ya, maka kita dapat menyesuaikan next dari node ini untuk menunjuk ke None, sehingga node terakhir (tail) yang lama akan dihapus dari linked list, dan juga menyesuaikan tail untuk menunjuk ke node ini sebagai tail baru.
                            break # Keluar dari loop karena kita telah menemukan node sebelum tail.
                        node = node.next # Melanjutkan iterasi ke node berikutnya dengan mengakses atribut next dari node saat ini. Ini akan terus dilakukan hingga mencapai akhir linked list atau menemukan node sebelum tail.
                    node.next = None # Menetapkan next dari node yang ditemukan (node sebelum tail) ke None, sehingga node terakhir (tail) yang lama akan dihapus dari linked list.
                    self.tail = node # Menetapkan tail untuk menunjuk ke node yang baru saja ditemukan (node sebelum tail).
            else: # Jika lokasi yang diberikan adalah selain 0 atau 1, maka kita akan menghapus node pada posisi tertentu dalam linked list. Kita perlu menavigasi ke posisi tersebut untuk menemukan node yang akan dihapus, dan juga menyesuaikan next dari node sebelumnya untuk menunjuk ke node berikutnya setelah node yang dihapus.
                tempNode = self.head # Memulai iterasi dari node pertama (head) dalam linked list untuk mencari node pada posisi tertentu yang akan dihapus. Kita akan menggunakan variabel tempNode untuk melacak posisi saat menavigasi melalui linked list untuk menemukan node yang akan dihapus.
                index = 0 # Menginisialisasi indeks untuk melacak posisi saat menavigasi melalui linked list. Kita akan menggunakan indeks ini untuk menentukan kapan kita mencapai lokasi yang diinginkan untuk menghapus node.
                while index < location-1: # Melakukan iterasi melalui linked list hingga mencapai posisi sebelum lokasi yang diinginkan (location - 1). Ini karena kita ingin menghapus node pada posisi location, sehingga kita perlu menemukan node sebelum node yang akan dihapus untuk menyesuaikan referensi next.
                    tempNode = tempNode.next # Melanjutkan iterasi ke node berikutnya dengan mengakses atribut next dari tempNode saat ini. Ini akan terus dilakukan hingga mencapai posisi yang diinginkan untuk menghapus node.
                    index += 1 # Meningkatkan indeks setelah setiap iterasi untuk melacak posisi saat menavigasi melalui linked list.
                nextNode = tempNode.next # Setelah mencapai posisi yang diinginkan, kita menyimpan referensi ke node berikutnya (nextNode) yang saat ini berada di posisi location. Ini akan digunakan untuk menyesuaikan referensi next dari node sebelum node yang akan dihapus untuk menunjuk ke node setelah node yang akan dihapus.
                tempNode.next = nextNode.next # Menetapkan next dari tempNode untuk menunjuk ke node setelah nextNode, sehingga node pada posisi location (nextNode) akan dihapus dari linked list. Ini menyelesaikan proses penghapusan node pada posisi tertentu dalam linked list.
    # Delete entire SLL
    def deleteEntireSLL(self): # Metode untuk menghapus seluruh linked list. Ini akan mengatur head dan tail ke None, sehingga semua node dalam linked list akan dihapus dan linked list akan menjadi kosong.
        if self.head is None: # Memeriksa apakah linked list saat ini kosong (head adalah None). Jika ya, maka tidak ada linked list untuk dihapus, dan kita dapat mencetak pesan yang sesuai.
            print("SLL does not exist") # Mencetak pesan yang menunjukkan bahwa linked list tidak ada atau kosong, karena head adalah None. Ini berarti kita tidak dapat menghapus linked list yang tidak ada.
        else: # Jika linked list tidak kosong, maka kita dapat melanjutkan untuk menghapus seluruh linked list dengan mengatur head dan tail ke None.
            self.head = None # Menetapkan head ke None, sehingga semua node dalam linked list akan dihapus dan linked list akan menjadi kosong.
            self.tail = None # Menetapkan tail ke None, sehingga semua node dalam linked list akan dihapus dan linked list akan menjadi kosong. Setelah kedua atribut ini diatur ke None, linked list tidak lagi memiliki referensi ke node mana pun, sehingga semua node dalam linked list akan dihapus oleh garbage collector.

singlyLinkedList = SLinkedList() # Membuat instance baru dari class SLinkedList, yang akan digunakan untuk mengelola linked list yang kita buat. Instance ini akan memiliki atribut head dan tail yang diinisialisasi ke None, serta metode untuk menyisipkan, menelusuri, mencari, dan menghapus node dalam linked list. Kita akan menggunakan instance ini untuk melakukan operasi pada linked list yang kita buat.
singlyLinkedList.insertSLL(44,6) # Memanggil metode insertSLL pada instance singlyLinkedList untuk menyisipkan node baru dengan nilai 44 pada lokasi 6 dalam linked list. Karena linked list saat ini kosong, node baru ini akan menjadi head dan tail dari linked list.
print([node.value for node in singlyLinkedList]) # Mencetak daftar nilai dari semua node dalam linked list dengan menggunakan list comprehension. Ini akan menghasilkan daftar yang berisi nilai dari setiap node dalam linked list, dimulai dari head hingga tail. Dalam kasus ini, karena kita baru saja menyisipkan satu node dengan nilai 44, outputnya akan menjadi [44].

node1 = Node(1) # Membuat node baru dengan nilai 1 menggunakan class Node. Ini akan menjadi node pertama yang kita buat secara eksplisit, dan kita akan menghubungkannya ke linked list yang sudah memiliki node dengan nilai 44. Node ini akan memiliki atribut value yang diatur ke 1 dan next yang diatur ke None saat dibuat.
node2 = Node(2) # Membuat node baru dengan nilai 2 menggunakan class Node. Ini akan menjadi node kedua yang kita buat secara eksplisit, dan kita akan menghubungkannya ke linked list yang sudah memiliki node dengan nilai 44 dan node dengan nilai 1. Node ini akan memiliki atribut value yang diatur ke 2 dan next yang diatur ke None saat dibuat.

singlyLinkedList.head = node1 # Menetapkan node1 sebagai head dari linked list, sehingga node dengan nilai 1 akan menjadi node pertama dalam linked list. Ini akan menggantikan node dengan nilai 44 sebagai head, dan node dengan nilai 44 akan tetap menjadi tail dari linked list karena kita belum mengubahnya.
singlyLinkedList.head.next = node2 # Menetapkan next dari head (node dengan nilai 1) untuk menunjuk ke node2, sehingga node dengan nilai 2 akan menjadi node kedua dalam linked list setelah node dengan nilai 1. Ini menghubungkan node1 dan node2 dalam linked list, sehingga kita sekarang memiliki linked list yang terdiri dari node dengan nilai 1 diikuti oleh node dengan nilai 2, dan node dengan nilai 44 tetap menjadi tail dari linked list karena kita belum mengubahnya.
singlyLinkedList.tail = node2 # Menetapkan node2 sebagai tail dari linked list, sehingga node dengan nilai 2 akan menjadi node terakhir dalam linked list. Ini akan menggantikan node dengan nilai 44 sebagai tail, dan sekarang kita memiliki linked list yang terdiri dari node dengan nilai 1 diikuti oleh node dengan nilai 2, dan node dengan nilai 44 tidak lagi menjadi bagian dari linked list karena kita telah mengubah head dan tail untuk menunjuk ke node1 dan node2.

singlyLinkedList.insertSLL(3,1) # Memanggil metode insertSLL pada instance singlyLinkedList untuk menyisipkan node baru dengan nilai 3 pada lokasi 1 dalam linked list. Karena lokasi 1 menunjukkan bahwa node baru akan disisipkan di akhir linked list, node baru ini akan menjadi tail baru dari linked list, dan next dari tail lama (node dengan nilai 44) akan menunjuk ke node baru ini.
singlyLinkedList.insertSLL(4,1) # Memanggil metode insertSLL pada instance singlyLinkedList untuk menyisipkan node baru dengan nilai 4 pada lokasi 1 dalam linked list. Karena lokasi 1 menunjukkan bahwa node baru akan disisipkan di akhir linked list, node baru ini akan menjadi tail baru dari linked list, dan next dari tail lama (node dengan nilai 3) akan menunjuk ke node baru ini.
print([node.value for node in singlyLinkedList]) # Mencetak daftar nilai dari semua node dalam linked list dengan menggunakan list comprehension. Ini akan menghasilkan daftar yang berisi nilai dari setiap node dalam linked list, dimulai dari head hingga tail. Dalam kasus ini, setelah menyisipkan node dengan nilai 3 dan 4 di akhir linked list, outputnya akan menjadi [44, 3, 4].
singlyLinkedList.insertSLL(5,3) # Memanggil metode insertSLL pada instance singlyLinkedList untuk menyisipkan node baru dengan nilai 5 pada lokasi 3 dalam linked list. Karena lokasi 3 menunjukkan bahwa node baru akan disisipkan di posisi tertentu dalam linked list, kita perlu menavigasi ke posisi tersebut untuk menyisipkan node baru. Dalam kasus ini, node baru dengan nilai 5 akan disisipkan setelah node dengan nilai 3 dan sebelum node dengan nilai 4 dalam linked list.
print([node.value for node in singlyLinkedList]) # Mencetak daftar nilai dari semua node dalam linked list dengan menggunakan list comprehension. Ini akan menghasilkan daftar yang berisi nilai dari setiap node dalam linked list, dimulai dari head hingga tail. Dalam kasus ini, setelah menyisipkan node dengan nilai 5 di posisi tertentu dalam linked list, outputnya akan menjadi [44, 3, 5, 4].

# Output:
# [44]
# [44, 3, 4]
# [44, 3, 5, 4]
