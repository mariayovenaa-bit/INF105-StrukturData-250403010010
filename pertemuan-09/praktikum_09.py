
from custom_queue import LinkedQueue


# ==========================================
# 1. CLASS TREE NODE
# ==========================================

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# ==========================================
# 2. CLASS BINARY TREE
# ==========================================

class BinaryTree:
    def __init__(self, root=None):
        self.root = root

    # Menghitung tinggi pohon
    def get_height(self, node=None):
        if node is None:
            node = self.root
            if node is None:
                return -1

        tinggi_kiri = self.get_height(node.left) if node.left else -1
        tinggi_kanan = self.get_height(node.right) if node.right else -1

        return 1 + max(tinggi_kiri, tinggi_kanan)

    # Menghitung jumlah seluruh simpul
    def count_nodes(self, node=None):
        if node is None:
            node = self.root
            if node is None:
                return 0

        kiri = self.count_nodes(node.left) if node.left else 0
        kanan = self.count_nodes(node.right) if node.right else 0

        return 1 + kiri + kanan

    # Menghitung jumlah daun
    def count_leaves(self, node=None):
        if node is None:
            node = self.root
            if node is None:
                return 0

        if node.left is None and node.right is None:
            return 1

        kiri = self.count_leaves(node.left) if node.left else 0
        kanan = self.count_leaves(node.right) if node.right else 0

        return kiri + kanan

    # ======================================
    # DFS REKURSIF
    # ======================================

    # DFS Pre-Order
    def preorder(self, node):
        if node is None:
            return []

        return (
            [node.data]
            + self.preorder(node.left)
            + self.preorder(node.right)
        )

    # DFS In-Order
    def inorder(self, node):
        if node is None:
            return []

        return (
            self.inorder(node.left)
            + [node.data]
            + self.inorder(node.right)
        )

    # DFS Post-Order
    def postorder(self, node):
        if node is None:
            return []

        return (
            self.postorder(node.left)
            + self.postorder(node.right)
            + [node.data]
        )

    # ======================================
    # DFS TRAVERSAL SESUAI TUGAS 2
    # ======================================

    # Pre-Order: Node -> Left -> Right
    def preorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)

        return result

    # In-Order: Left -> Node -> Right
    def inorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)

        return result

    # Post-Order: Left -> Right -> Node
    def postorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)

        return result

    # ======================================
    # DFS ITERATIF
    # ======================================

    # DFS Pre-Order Iteratif
    def preorder_iterative(self):
        if self.root is None:
            return []

        hasil = []
        stack = [self.root]

        while stack:
            node = stack.pop()
            hasil.append(node.data)

            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)

        return hasil

    # DFS In-Order Iteratif
    def inorder_iterative(self):
        hasil = []
        stack = []
        current = self.root

        while current or stack:
            while current:
                stack.append(current)
                current = current.left

            current = stack.pop()
            hasil.append(current.data)
            current = current.right

        return hasil

    # DFS Post-Order Iteratif
    def postorder_iterative(self):
        if self.root is None:
            return []

        hasil = []
        stack1 = [self.root]
        stack2 = []

        while stack1:
            node = stack1.pop()
            stack2.append(node)

            if node.left:
                stack1.append(node.left)

            if node.right:
                stack1.append(node.right)

        while stack2:
            hasil.append(stack2.pop().data)

        return hasil

    # ======================================
    # BFS / LEVEL ORDER
    # ======================================

    def level_order(self):
        if self.root is None:
            return []

        hasil = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            node = queue.dequeue()
            hasil.append(node.data)

            if node.left:
                queue.enqueue(node.left)

            if node.right:
                queue.enqueue(node.right)

        return hasil


# ==========================================
# 3. REKONSTRUKSI POHON
# ==========================================

def build_tree_from_traversal(preorder, inorder):
    if len(preorder) != len(inorder):
        raise ValueError("Jumlah data traversal harus sama")

    if len(set(preorder)) != len(preorder):
        raise ValueError("Data simpul harus unik")

    if set(preorder) != set(inorder):
        raise ValueError("Data preorder dan inorder harus sama")

    posisi_inorder = {
        data: posisi for posisi, data in enumerate(inorder)
    }

    def buat_pohon(pre, batas_kiri, batas_kanan):
        if batas_kiri > batas_kanan:
            return None

        if not pre:
            raise ValueError("Data traversal tidak valid")

        root_data = pre[0]
        posisi = posisi_inorder[root_data]

        if posisi < batas_kiri or posisi > batas_kanan:
            raise ValueError("Urutan traversal tidak valid")

        jumlah_kiri = posisi - batas_kiri

        root = TreeNode(root_data)

        root.left = buat_pohon(
            pre[1:1 + jumlah_kiri],
            batas_kiri,
            posisi - 1
        )

        root.right = buat_pohon(
            pre[1 + jumlah_kiri:],
            posisi + 1,
            batas_kanan
        )

        return root

    root = buat_pohon(preorder, 0, len(inorder) - 1)

    return BinaryTree(root)


# ==========================================
# 4. MENGHITUNG TOTAL UKURAN DIREKTORI
# ==========================================

def calculate_total_size(node):
    if node is None:
        return 0

    # Menghitung ukuran anak kiri
    ukuran_kiri = calculate_total_size(node.left)

    # Menghitung ukuran anak kanan
    ukuran_kanan = calculate_total_size(node.right)

    # Menghitung ukuran simpul sekarang
    return ukuran_kiri + ukuran_kanan + node.data["size"]


# ==========================================
# 5. MENAMPILKAN STRUKTUR POHON
# ==========================================

def tampilkan_pohon():
    print("\n=== GAMBAR STRUKTUR BINARY TREE ===")
    print("       A")
    print("      / \\")
    print("     B   C")
    print("    / \\   \\")
    print("   D   E   F")


# ==========================================
# 6. PROGRAM UTAMA
# ==========================================

if __name__ == "__main__":

    # Membuat Binary Tree
    root = TreeNode("A")
    root.left = TreeNode("B")
    root.right = TreeNode("C")
    root.left.left = TreeNode("D")
    root.left.right = TreeNode("E")
    root.right.right = TreeNode("F")

    tree = BinaryTree(root)

    # Menampilkan struktur pohon
    tampilkan_pohon()

    # ======================================
    # PROPERTI BINARY TREE
    # ======================================

    print("\n=== PROPERTI BINARY TREE ===")
    print("Tinggi pohon:", tree.get_height())
    print("Jumlah simpul:", tree.count_nodes())
    print("Jumlah daun:", tree.count_leaves())

    # ======================================
    # DFS REKURSIF
    # ======================================

    print("\n=== DFS REKURSIF ===")
    print("Pre-Order:", tree.preorder(tree.root))
    print("In-Order:", tree.inorder(tree.root))
    print("Post-Order:", tree.postorder(tree.root))

    # ======================================
    # DFS TRAVERSAL TUGAS 2
    # ======================================

    print("\n=== DFS TRAVERSAL TUGAS 2 ===")
    print("Pre-Order:", tree.preorder_traversal(tree.root))
    print("In-Order:", tree.inorder_traversal(tree.root))
    print("Post-Order:", tree.postorder_traversal(tree.root))

    # ======================================
    # DFS ITERATIF
    # ======================================

    print("\n=== DFS ITERATIF ===")
    print("Pre-Order:", tree.preorder_iterative())
    print("In-Order:", tree.inorder_iterative())
    print("Post-Order:", tree.postorder_iterative())

    # ======================================
    # BFS / LEVEL ORDER
    # ======================================

    print("\n=== BFS / LEVEL ORDER ===")
    print("Level-Order:", tree.level_order())

    # ======================================
    # STUDI KASUS UKURAN DIREKTORI
    # ======================================

    folder_root = TreeNode({"name": "Root", "size": 0})

    # Folder Dokumen dan Media
    folder_root.left = TreeNode({
        "name": "Dokumen", "size": 0
    })

    folder_root.right = TreeNode({
        "name": "Media", "size": 0
    })

    # Isi folder Dokumen
    folder_root.left.left = TreeNode({
        "name": "Skripsi.pdf", "size": 2400
    })

    folder_root.left.right = TreeNode({
        "name": "Laporan.docx", "size": 600
    })

    # Isi folder Media
    folder_root.right.right = TreeNode({
        "name": "Video_Demo.mp4", "size": 15000
    })

    # Menghitung total ukuran direktori
    total_ukuran = calculate_total_size(folder_root)

    print("\n=== UKURAN DIREKTORI ===")
    print("Total ukuran Root:", total_ukuran, "KB")

    # ======================================
    # REKONSTRUKSI POHON
    # ======================================

    print("\n=== REKONSTRUKSI POHON ===")

    data_preorder = ["A", "B", "D", "E", "C", "F"]
    data_inorder = ["D", "B", "E", "A", "C", "F"]

    pohon_baru = build_tree_from_traversal(
        data_preorder,
        data_inorder
    )

    print(
        "Hasil Post-Order:",
        pohon_baru.postorder(pohon_baru.root)
    )

   