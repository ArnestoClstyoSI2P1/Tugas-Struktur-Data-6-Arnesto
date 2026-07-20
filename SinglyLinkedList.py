#   Created by Elshad Karimov on 27/04/2020.
#   Copyright © 2020 AppMillers. All rights reserved.

class Node: # mendefinisikan tipe data untuk node dalam linked list, yang memiliki atribut value untuk menyimpan data dan next untuk menunjuk ke node berikutnya dalam list.
    def __init__(self, value=None): # konstruktor untuk kelas Node yang menerima nilai sebagai parameter dan menginisialisasi atribut value dengan nilai tersebut, serta mengatur next ke None karena node baru belum terhubung ke node lain dalam linked list.
        self.value = value # inisialisasi atribut value untuk menyimpan data yang diberikan saat membuat instance baru dari kelas Node. Nilai ini dapat berupa tipe data apa pun yang ingin disimpan dalam node, seperti angka, string, atau objek lainnya.
        self.next = None # inisialisasi atribut next untuk menunjuk ke node berikutnya dalam linked list, yang awalnya diatur ke None karena node baru belum terhubung ke node lain.

class SLinkedList: # mendefinisikan kelas untuk singly linked list, yang memiliki atribut head untuk menunjuk ke node pertama dalam list dan tail untuk menunjuk ke node terakhir dalam list. Kelas ini juga memiliki berbagai metode untuk operasi pada linked list seperti penyisipan, penelusuran, pencarian, dan penghapusan node.
    def __init__(self): # konstruktor untuk kelas SLinkedList yang menginisialisasi head dan tail ke None, menunjukkan bahwa linked list awalnya kosong tanpa node apapun.
        self.head = None # inisialisasi referensi ke node pertama (head) dalam linked list, yang awalnya diatur ke None karena linked list belum memiliki node apapun.
        self.tail = None # inisialisasi referensi ke node terakhir (tail) dalam linked list, yang awalnya diatur ke None karena linked list belum memiliki node apapun.
    def __iter__(self): # metode khusus untuk membuat objek SLinkedList dapat diiterasi, memungkinkan kita untuk menggunakan loop atau list comprehension untuk mengakses setiap node dalam linked list. Metode ini menggunakan generator untuk menghasilkan node satu per satu saat iterasi berlangsung.
        node = self.head # mulai iterasi dari node pertama (head) dalam linked list dengan menyimpan referensi ke node tersebut dalam variabel node.
        while node: # selama masih ada node yang valid (yaitu, node tidak None), lakukan iterasi untuk menghasilkan setiap node dalam linked list.
            yield node # menghasilkan node saat ini sebagai bagian dari iterasi, memungkinkan kita untuk mengakses nilai dan atribut node tersebut di luar metode ini.
            node = node.next # lanjutkan iterasi ke node berikutnya dalam linked list dengan memperbarui variabel node untuk menunjuk ke node berikutnya menggunakan atribut next dari node saat ini.
    # insert in Linked List
    # def insertSLL(self, value, location): 
    #     newNode = Node(value) 
    #     if self.head is None: 
    #         self.head = newNode 
    #         self.tail = newNode 
    #     else:
    #         if location == 0: 
    #             newNode.next = self.head 
    #             self.head = newNode
    #         elif location == -1: 
    #             newNode.next = None 
    #             self.tail.next = newNode 
    #             self.tail = newNode # k
    #         else:
    #             tempNode = self.head 
    #             index = 0 
    #             while index < location - 1: 
    #                 if tempNode.next == None:
    #                     break 
    #                 tempNode = tempNode.next 
    #                 index += 1 
    #             nextNode = tempNode.next 
    #             tempNode.next = newNode 
    #             newNode.next = nextNode 
    #             if tempNode == self.tail: 
    #                 self.tail=newNode 
    def insertSLL(self, value, location): # fungsi untuk menyisipkan node baru dengan nilai tertentu pada lokasi tertentu dalam linked list. Fungsi ini menangani tiga kasus utama: penyisipan di awal list (location == 0), penyisipan di akhir list (location == -1), dan penyisipan di tengah list (location > 0). Dalam setiap kasus, fungsi memastikan bahwa referensi head dan tail diperbarui dengan benar untuk menjaga integritas linked list.
        newNode = Node(value) # membuat instance baru dari kelas Node dengan nilai yang diberikan, yang akan menjadi node baru yang akan disisipkan ke dalam linked list.
        if self.head is None: # jika linked list masih kosong (yaitu, head adalah None), maka node baru yang dibuat akan menjadi node pertama dalam linked list. Dalam hal ini, kita perlu menetapkan head dan tail untuk menunjuk ke node baru tersebut, karena itu akan menjadi satu-satunya node dalam linked list.
            self.head = newNode # tetapkan node baru sebagai kepala linked list karena ini adalah node pertama yang ditambahkan ke list
            self.tail = newNode # tetapkan node baru sebagai ekor linked list karena ini adalah node pertama yang ditambahkan ke list, sehingga juga merupakan node terakhir dalam list
        else: # jika linked list sudah memiliki setidaknya satu node, kita perlu menentukan di mana node baru akan disisipkan berdasarkan nilai lokasi yang diberikan. Kita akan menangani tiga kasus utama: penyisipan di awal list, penyisipan di akhir list, dan penyisipan di tengah list.
            if location == 0: # jika lokasi adalah 0, maka kita ingin menyisipkan node baru di awal linked list. Dalam hal ini, next dari node baru akan menunjuk ke head saat ini, kemudian head akan diperbarui untuk menunjuk ke node baru, sehingga node baru menjadi node pertama dalam linked list.
                newNode.next = self.head # sambungkan node baru ke node pertama saat ini dengan menetapkan next dari node baru untuk menunjuk ke head saat ini. Ini memastikan bahwa node baru akan menjadi node pertama dalam linked list setelah disisipkan.
                self.head = newNode # perbarui head untuk menunjuk ke node baru. Setelah ini, node baru akan menjadi node pertama dalam linked list.
            elif location == -1: # jika lokasi adalah -1, maka kita ingin menyisipkan node baru di akhir linked list. Dalam hal ini, next dari node baru akan menjadi None karena akan menjadi node terakhir, kemudian next dari tail saat ini akan diperbarui untuk menunjuk ke node baru, dan tail akan diperbarui untuk menunjuk ke node baru sebagai node terakhir dalam list.
                newNode.next = None # karena node baru akan menjadi node terakhir dalam linked list, next dari node baru diatur ke None untuk menunjukkan bahwa tidak ada node setelahnya.
                self.tail.next = newNode # sambungkan node baru ke akhir linked list dengan memperbarui next dari tail saat ini untuk menunjuk ke node baru. Ini memastikan bahwa node baru akan menjadi node terakhir dalam linked list setelah disisipkan.
                self.tail = newNode # perbarui tail untuk menunjuk ke node baru. Setelah ini, node baru akan menjadi node terakhir dalam linked list.
            else: # jika lokasi adalah nilai positif lainnya, maka kita ingin menyisipkan node baru di tengah linked list pada posisi tertentu. Dalam hal ini, kita perlu menavigasi ke node sebelum posisi target (yaitu, location - 1) untuk menyisipkan node baru di antara node tersebut dan node berikutnya. Kita akan memperbarui next dari node sebelum posisi target untuk menunjuk ke node baru, dan next dari node baru untuk menunjuk ke node yang sebelumnya berada di posisi target.
                tempNode = self.head # mulai dari kepala linked list untuk mencari node sebelum posisi target (yaitu, location - 1) dengan menggunakan variabel tempNode sebagai penunjuk sementara selama pencarian.
                index = 0 # inisialisasi penghitung posisi untuk melacak posisi saat menavigasi melalui linked list. Kita akan menggunakan index untuk menentukan kapan kita telah mencapai node sebelum posisi target (yaitu, location - 1) selama iterasi.
                while index < location - 1: # selama index masih kurang dari location - 1, kita akan terus menavigasi melalui linked list untuk mencari node sebelum posisi target. Ini memastikan bahwa kita berhenti tepat sebelum node di lokasi target, sehingga kita dapat menyisipkan node baru di antara node tersebut dan node berikutnya.
                    if tempNode.next == None: # jika next dari tempNode adalah None, itu berarti kita telah mencapai akhir linked list sebelum menemukan posisi target. Dalam hal ini, kita harus menghentikan iterasi karena tidak ada node lebih lanjut untuk dinavigasi, dan kita tidak dapat menyisipkan node baru di posisi yang melebihi panjang linked list saat ini.
                        break # hentikan iterasi karena kita telah mencapai akhir linked list tanpa menemukan posisi target yang valid untuk penyisipan node baru.
                    tempNode = tempNode.next # lanjutkan ke node berikutnya dalam linked list dengan memperbarui tempNode untuk menunjuk ke node berikutnya menggunakan atribut next dari tempNode saat ini selama iterasi untuk mencari node sebelum posisi target (yaitu, location - 1).
                    index += 1 # tambahkan 1 ke index untuk melacak posisi saat menavigasi melalui linked list selama iterasi untuk mencari node sebelum posisi target (yaitu, location - 1) dalam linked list untuk penyisipan node baru di tengah linked list.
                nextNode = tempNode.next # simpan referensi ke node yang saat ini berada di posisi target (yaitu, node setelah tempNode) dalam variabel nextNode sebelum kita menyisipkan node baru. Ini penting karena kita perlu menghubungkan node baru ke node berikutnya setelah menyisipkan node baru di antara tempNode dan nextNode.
                tempNode.next = newNode # sambungkan node sebelum posisi target (tempNode) ke node baru dengan memperbarui next dari tempNode untuk menunjuk ke node baru. Ini memastikan bahwa node baru akan disisipkan di antara tempNode dan nextNode dalam linked list.
                newNode.next = nextNode # sambungkan node baru ke node berikutnya (nextNode) dengan memperbarui next dari node baru untuk menunjuk ke nextNode. Ini memastikan bahwa node baru akan terhubung dengan benar ke node berikutnya dalam linked list setelah disisipkan di antara tempNode dan nextNode.
                if tempNode == self.tail: # jika tempNode adalah tail saat ini, itu berarti kita menyisipkan node baru setelah node terakhir dalam linked list. Dalam hal ini, kita perlu memperbarui tail untuk menunjuk ke node baru karena node baru sekarang menjadi node terakhir dalam linked list setelah disisipkan.
                    self.tail = newNode # perbarui tail untuk menunjuk ke node baru karena node baru sekarang menjadi node terakhir dalam linked list setelah disisipkan di antara tempNode dan nextNode. Ini memastikan bahwa referensi tail tetap akurat setelah penyisipan node baru di tengah linked list.
    # Traverse Singly Linked List
    def traverseSLL(self): # fungsi untuk menelusuri seluruh linked list dan mencetak nilai dari setiap node dalam linked list. Fungsi ini memulai penelusuran dari head dan terus mengikuti referensi next dari setiap node hingga mencapai akhir linked list (yaitu, ketika node menjadi None). Selama penelusuran, fungsi mencetak nilai dari setiap node yang ditemui.
        if self.head is None: # jika linked list kosong (yaitu, head adalah None), maka tidak ada node untuk ditelusuri. Dalam hal ini, kita akan mencetak pesan yang menyatakan bahwa linked list tidak ada atau kosong.
            print("The Singly Linked List does not exist") # tampilkan pesan bahwa linked list tidak ada atau kosong karena head adalah None, yang menunjukkan bahwa tidak ada node dalam linked list untuk ditelusuri.
        else: # jika linked list memiliki setidaknya satu node, kita akan memulai penelusuran dari head dan terus mengikuti referensi next dari setiap node untuk mencetak nilai dari setiap node dalam linked list hingga mencapai akhir linked list (yaitu, ketika node menjadi None).
            node = self.head # mulai penelusuran dari node pertama (head) dalam linked list dengan menyimpan referensi ke node tersebut dalam variabel node.
            while node is not None: # selama masih ada node yang valid (yaitu, node tidak None), lakukan penelusuran untuk mencetak nilai dari setiap node dalam linked list.
                print(node.value) # cetak nilai dari node saat ini selama penelusuran linked list untuk menampilkan nilai dari setiap node yang ditemui dalam linked list.
                node = node.next # lanjutkan penelusuran ke node berikutnya dalam linked list dengan memperbarui variabel node untuk menunjuk ke node berikutnya menggunakan atribut next dari node saat ini selama iterasi untuk menelusuri seluruh linked list dan mencetak nilai dari setiap node dalam linked list.
    # Search for a node in Singly Linked List
    def searchSLL(self, nodeValue): # fungsi untuk mencari node dengan nilai tertentu dalam linked list. Fungsi ini memulai pencarian dari head dan terus mengikuti referensi next dari setiap node untuk membandingkan nilai node dengan nilai yang dicari (nodeValue). Jika nilai ditemukan, fungsi mengembalikan nilai tersebut. Jika pencarian selesai tanpa menemukan nilai, fungsi mengembalikan pesan bahwa nilai tidak ditemukan dalam linked list.
        if self.head is None: # jika linked list kosong (yaitu, head adalah None), maka tidak ada node untuk dicari. Dalam hal ini, kita akan mengembalikan pesan yang menyatakan bahwa linked list tidak ada atau kosong.
            return "The list does not exist" # kembalikan pesan bahwa linked list tidak ada atau kosong karena head adalah None, yang menunjukkan bahwa tidak ada node dalam linked list untuk dicari.
        else: # jika linked list memiliki setidaknya satu node, kita akan memulai pencarian dari head dan terus mengikuti referensi next dari setiap node untuk membandingkan nilai node dengan nilai yang dicari (nodeValue) hingga menemukan nilai tersebut atau mencapai akhir linked list (yaitu, ketika node menjadi None).
            node = self.head # mulai pencarian dari node pertama (head) dalam linked list dengan menyimpan referensi ke node tersebut dalam variabel node.
            while node is not None: # selama masih ada node yang valid (yaitu, node tidak None), lakukan pencarian untuk membandingkan nilai dari setiap node dengan nilai yang dicari (nodeValue) dalam linked list.
                if node.value == nodeValue: # jika nilai dari node saat ini sama dengan nilai yang dicari (nodeValue), maka kita telah menemukan node yang sesuai dengan kriteria pencarian. Dalam hal ini, kita akan mengembalikan nilai tersebut sebagai hasil pencarian.
                    return node.value # kembalikan nilai dari node yang ditemukan selama pencarian dalam linked list jika nilai tersebut sama dengan nilai yang dicari (nodeValue).
                node = node.next # lanjutkan pencarian ke node berikutnya dalam linked list dengan memperbarui variabel node untuk menunjuk ke node berikutnya menggunakan atribut next dari node saat ini selama iterasi untuk mencari node dengan nilai tertentu dalam linked list. Jika pencarian selesai tanpa menemukan nilai yang dicari, kita akan mengembalikan pesan bahwa nilai tersebut tidak ditemukan dalam linked list.
            return "The value does not exist in this list" # kembalikan pesan bahwa nilai yang dicari (nodeValue) tidak ditemukan dalam linked list setelah pencarian selesai dan kita telah mencapai akhir linked list (yaitu, ketika node menjadi None) tanpa menemukan nilai tersebut.

    #  Delete a node from Singly Linked List
    def deleteNode(self, location): # fungsi untuk menghapus node dari linked list berdasarkan lokasi tertentu. Fungsi ini menangani tiga kasus utama: penghapusan node pertama (location == 0), penghapusan node terakhir (location == -1), dan penghapusan node di tengah linked list (location > 0). Dalam setiap kasus, fungsi memastikan bahwa referensi head dan tail diperbarui dengan benar untuk menjaga integritas linked list setelah penghapusan node.
        if self.head is None: # jika linked list kosong (yaitu, head adalah None), maka tidak ada node untuk dihapus. Dalam hal ini, kita akan mencetak pesan yang menyatakan bahwa linked list tidak ada atau kosong, sehingga tidak ada node yang dapat dihapus.
            print("The SLL does not exist") # tampilkan pesan bahwa linked list tidak ada atau kosong karena head adalah None, yang menunjukkan bahwa tidak ada node dalam linked list untuk dihapus.
        else: # jika linked list memiliki setidaknya satu node, kita akan menentukan node mana yang akan dihapus berdasarkan nilai lokasi yang diberikan. Kita akan menangani tiga kasus utama: penghapusan node pertama, penghapusan node terakhir, dan penghapusan node di tengah linked list.
            if location == 0: # jika lokasi adalah 0, maka kita ingin menghapus node pertama dalam linked list. Dalam hal ini, kita perlu memperbarui head untuk menunjuk ke node berikutnya setelah node pertama, dan jika node pertama adalah satu-satunya node dalam linked list (yaitu, head sama dengan tail), kita juga perlu memperbarui tail untuk menjadi None karena linked list akan menjadi kosong setelah penghapusan node pertama.
                if self.head == self.tail: # jika head sama dengan tail, itu berarti hanya ada satu node dalam linked list. Dalam hal ini, setelah kita menghapus node tersebut, linked list akan menjadi kosong, sehingga kita perlu memperbarui head dan tail untuk menjadi None.
                    self.head = None # hapus kepala linked list dengan mengatur head ke None karena node pertama akan dihapus, sehingga linked list akan menjadi kosong setelah penghapusan node pertama.
                    self.tail = None # hapus ekor linked list dengan mengatur tail ke None karena node pertama akan dihapus, sehingga linked list akan menjadi kosong setelah penghapusan node pertama.
                else: # jika ada lebih dari satu node dalam linked list, kita hanya perlu memperbarui head untuk menunjuk ke node berikutnya setelah node pertama, sehingga node pertama akan dihapus dari linked list dan head akan menunjuk ke node kedua sebagai node pertama yang baru dalam linked list.
                    self.head = self.head.next # perbarui head untuk menunjuk ke node berikutnya setelah node pertama dengan mengatur head ke head.next. Ini akan menghapus node pertama dari linked list karena head sekarang menunjuk ke node kedua sebagai node pertama yang baru dalam linked list setelah penghapusan node pertama.
            elif location == -1: # jika lokasi adalah -1, maka kita ingin menghapus node terakhir dalam linked list. Dalam hal ini, kita perlu menavigasi ke node sebelum node terakhir (yaitu, node sebelum tail) untuk memperbarui next dari node tersebut menjadi None, dan kemudian memperbarui tail untuk menunjuk ke node tersebut sebagai node terakhir yang baru dalam linked list setelah penghapusan node terakhir.
                if self.head == self.tail: # jika head sama dengan tail, itu berarti hanya ada satu node dalam linked list. Dalam hal ini, setelah kita menghapus node tersebut, linked list akan menjadi kosong, sehingga kita perlu memperbarui head dan tail untuk menjadi None.
                    self.head = None # hapus kepala linked list dengan mengatur head ke None karena node terakhir akan dihapus, sehingga linked list akan menjadi kosong setelah penghapusan node terakhir.
                    self.tail = None # hapus ekor linked list dengan mengatur tail ke None karena node terakhir akan dihapus, sehingga linked list akan menjadi kosong setelah penghapusan node terakhir.
                else: # jika ada lebih dari satu node dalam linked list, kita perlu menavigasi ke node sebelum node terakhir (yaitu, node sebelum tail) untuk memperbarui next dari node tersebut menjadi None, dan kemudian memperbarui tail untuk menunjuk ke node tersebut sebagai node terakhir yang baru dalam linked list setelah penghapusan node terakhir.
                    node = self.head # mulai dari kepala linked list untuk mencari node sebelum node terakhir (yaitu, node sebelum tail) dengan menggunakan variabel node sebagai penunjuk sementara selama pencarian.
                    while node is not None: # selama masih ada node yang valid (yaitu, node tidak None), lakukan iterasi untuk mencari node sebelum node terakhir (yaitu, node sebelum tail) dalam linked list.
                        if node.next == self.tail: # jika next dari node saat ini adalah tail, itu berarti kita telah menemukan node sebelum node terakhir dalam linked list. Dalam hal ini, kita akan menghentikan iterasi karena kita telah menemukan node yang tepat untuk memperbarui next menjadi None dan memperbarui tail untuk menunjuk ke node tersebut sebagai node terakhir yang baru dalam linked list setelah penghapusan node terakhir.
                            break # hentikan iterasi karena kita telah menemukan node sebelum node terakhir (yaitu, node sebelum tail) dalam linked list yang perlu diperbarui untuk menghapus node terakhir.
                        node = node.next # lanjutkan ke node berikutnya dalam linked list dengan memperbarui variabel node untuk menunjuk ke node berikutnya menggunakan atribut next dari node saat ini selama iterasi untuk mencari node sebelum node terakhir (yaitu, node sebelum tail) dalam linked list untuk penghapusan node terakhir.
                    node.next = None # perbarui next dari node sebelum node terakhir (node) menjadi None untuk menghapus node terakhir dari linked list karena node terakhir akan dihapus, sehingga node sebelum node terakhir sekarang menjadi node terakhir yang baru dalam linked list setelah penghapusan node terakhir.
                    self.tail = node # perbarui tail untuk menunjuk ke node sebelum node terakhir (node) karena node terakhir akan dihapus, sehingga node sebelum node terakhir sekarang menjadi node terakhir yang baru dalam linked list setelah penghapusan node terakhir.
            else: # jika lokasi adalah nilai positif lainnya, maka kita ingin menghapus node di tengah linked list pada posisi tertentu. Dalam hal
                tempNode = self.head # mulai dari kepala linked list untuk mencari node sebelum posisi target (yaitu, location - 1) dengan menggunakan variabel tempNode sebagai penunjuk sementara selama pencarian.
                index = 0 # inisialisasi penghitung posisi untuk melacak posisi saat menavigasi melalui linked list. Kita akan menggunakan index untuk menentukan kapan kita telah mencapai node sebelum posisi target (yaitu, location - 1) selama iterasi.
                while index < location - 1: # selama index masih kurang dari location - 1, kita akan terus menavigasi melalui linked list untuk mencari node sebelum posisi target. Ini memastikan bahwa kita berhenti tepat sebelum node di lokasi target, sehingga kita dapat menghapus node di antara node tersebut dan node berikutnya.
                    tempNode = tempNode.next # lanjutkan ke node berikutnya dalam linked list dengan memperbarui tempNode untuk menunjuk ke node berikutnya menggunakan atribut next dari tempNode saat ini selama iterasi untuk mencari node sebelum posisi target (yaitu, location - 1) dalam linked list untuk penghapusan node di tengah linked list pada posisi tertentu.
                    index += 1 # tambahkan 1 ke index untuk melacak posisi saat menavigasi melalui linked list selama iterasi untuk mencari node sebelum posisi target (yaitu, location - 1) dalam linked list untuk penghapusan node di tengah linked list pada posisi tertentu.
                nextNode = tempNode.next # simpan referensi ke node yang saat ini berada di posisi target (yaitu, node setelah tempNode) dalam variabel nextNode sebelum kita menghapus node tersebut. Ini penting karena kita perlu menghubungkan node sebelum posisi target ke node berikutnya setelah menghapus node di antara tempNode dan nextNode.
                tempNode.next = nextNode.next # perbarui next dari node sebelum posisi target (tempNode) untuk menunjuk ke node setelah node yang akan dihapus (nextNode.next). Ini akan menghapus node di antara tempNode dan nextNode dari linked list dengan melewati node tersebut dan menghubungkan tempNode langsung ke node setelah nextNode.
    # Delete entire SLL
    def deleteEntireSLL(self): # fungsi untuk menghapus seluruh linked list dengan menghilangkan referensi ke semua node dalam linked list. Fungsi ini memeriksa apakah linked list kosong (yaitu, head adalah None) dan mencetak pesan jika linked list tidak ada. Jika linked list memiliki setidaknya satu node, fungsi akan menghapus semua node dengan mengatur head dan tail ke None, sehingga linked list menjadi kosong setelah penghapusan seluruh linked list.
        if self.head is None: # jika linked list kosong (yaitu, head adalah None), maka tidak ada node untuk dihapus. Dalam hal ini, kita akan mencetak pesan yang menyatakan bahwa linked list tidak ada atau kosong, sehingga tidak ada node yang dapat dihapus.
            print("The SLL does not exist") # tampilkan pesan bahwa linked list tidak ada atau kosong karena head adalah None, yang menunjukkan bahwa tidak ada node dalam linked list untuk dihapus.
        else: # jika linked list memiliki setidaknya satu node, kita akan menghapus seluruh linked list dengan menghilangkan referensi ke semua node dalam linked list. Kita dapat melakukan ini dengan mengatur head dan tail ke None, sehingga linked list menjadi kosong setelah penghapusan seluruh linked list.
            self.head = None # hapus referensi kepala linked list dengan mengatur head ke None karena kita ingin menghapus seluruh linked list, sehingga tidak ada node yang dapat diakses melalui head setelah penghapusan seluruh linked list.
            self.tail = None # hapus referensi ekor linked list dengan mengatur tail ke None karena kita ingin menghapus seluruh linked list, sehingga tidak ada node yang dapat diakses melalui tail setelah penghapusan seluruh linked list.


singlyLinkedList = SLinkedList() # buat instance baru dari kelas SLinkedList untuk merepresentasikan linked list yang akan kita operasikan.
singlyLinkedList.insertSLL(1, 1) # tambahkan nilai 1 di akhir list dengan memanggil metode insertSLL pada instance singlyLinkedList. Metode ini akan menyisipkan node baru dengan nilai 1 di akhir linked list karena lokasi yang diberikan adalah 1, yang menunjukkan bahwa node baru harus disisipkan di akhir linked list.
singlyLinkedList.insertSLL(2, 1) # tambahkan nilai 2 di akhir list dengan memanggil metode insertSLL pada instance singlyLinkedList. Metode ini akan menyisipkan node baru dengan nilai 2 di akhir linked list karena lokasi yang diberikan adalah 1, yang menunjukkan bahwa node baru harus disisipkan di akhir linked list setelah node dengan nilai 1.
singlyLinkedList.insertSLL(3, 1) # tambahkan nilai 3 di akhir list dengan memanggil metode insertSLL pada instance singlyLinkedList. Metode ini akan menyisipkan node baru dengan nilai 3 di akhir linked list karena lokasi yang diberikan adalah 1, yang menunjukkan bahwa node baru harus disisipkan di akhir linked list setelah node dengan nilai 2.
singlyLinkedList.insertSLL(4, 1) # tambahkan nilai 4 di akhir list dengan memanggil metode insertSLL pada instance singlyLinkedList. Metode ini akan menyisipkan node baru dengan nilai 4 di akhir linked list karena lokasi yang diberikan adalah 1, yang menunjukkan bahwa node baru harus disisipkan di akhir linked list setelah node dengan nilai 3.
singlyLinkedList.insertSLL(5,-1) # tambahkan nilai 5 di akhir list dengan memanggil metode insertSLL pada instance singlyLinkedList. Metode ini akan menyisipkan node baru dengan nilai 5 di akhir linked list karena lokasi yang diberikan adalah -1, yang menunjukkan bahwa node baru harus disisipkan di akhir linked list setelah node dengan nilai 4.
print([node.value for node in singlyLinkedList]) # mencetak daftar nilai dari semua node dalam linked list dengan menggunakan list comprehension. Ini akan menghasilkan daftar yang berisi nilai dari setiap node dalam linked list, dimulai dari head hingga tail. Dalam kasus ini, setelah menyisipkan node dengan nilai 1, 2, 3, 4, dan 5 di akhir linked list, outputnya akan menjadi [1, 2, 3, 4, 5].
singlyLinkedList.deleteEntireSLL() # memanggil metode deleteEntireSLL pada instance singlyLinkedList untuk menghapus seluruh linked list dengan menghilangkan referensi ke semua node.
print([node.value for node in singlyLinkedList]) # mencetak daftar nilai dari node dalam linked list setelah penghapusan, yang akan menghasilkan daftar kosong karena linked list telah dihapus.

# Output:
# [1, 2, 3, 4, 5]
# []




