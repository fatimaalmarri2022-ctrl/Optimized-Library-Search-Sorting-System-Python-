import csv
import sys
import math
import time
import random

# ==========================================
# 1️⃣ Load books from CSV
# ==========================================
def load_books_csv(filename):
    books = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for i, row in enumerate(reader):
                def safe_int(value, default=0):
                    try:
                        return int(value)
                    except:
                        return default

                def safe_float(value, default=0.0):
                    try:
                        return float(value)
                    except:
                        return default

                books.append({
                    'bookID': safe_int(row.get('bookID', i)),
                    'title': row.get('title', f"Book {i}"),
                    'authors': row.get('authors', "Unknown"),
                    'average_rating': safe_float(row.get('average_rating')),
                    'ratings_count': safe_int(row.get('ratings_count')),
                    'num_pages': safe_int(row.get('num_pages')),
                    'text_reviews_count': safe_int(row.get('text_reviews_count'))
                })

        print(f"✅ Loaded {len(books)} books.")
        return books
    except FileNotFoundError:
        print("❌ CSV file not found!")
        return []

# Quick Sort Algorithm – In-Place Divide and Conquer Sorting

# ==========================================
# 2️⃣ QuickSort with statistics tracking
# ==========================================
class QuickSortStats:
    def __init__(self):
        self.comparisons = 0
        self.max_recursion_depth = 0

def partition(arr, p, r, stats, key):
    """Partition function for QuickSort."""
    pivot = arr[r][key]
    i = p - 1
    for j in range(p, r):
        stats.comparisons += 1
        if arr[j][key] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[r] = arr[r], arr[i + 1]
    return i + 1

def quicksort_recursive(arr, p, r, stats, key, depth=1):
    """Recursive QuickSort function with recursion depth tracking."""
    if p < r:
        stats.max_recursion_depth = max(stats.max_recursion_depth, depth)
        q = partition(arr, p, r, stats, key)
        quicksort_recursive(arr, p, q - 1, stats, key, depth + 1)
        quicksort_recursive(arr, q + 1, r, stats, key, depth + 1)

def quicksort(arr, key):
    """Wrapper function to perform QuickSort and return stats."""
    stats = QuickSortStats()
    arr_copy = arr[:]
    quicksort_recursive(arr_copy, 0, len(arr_copy) - 1, stats, key)
    return arr_copy, stats

# ==========================================
# 3️⃣ Detect QuickSort Case Type
# ==========================================
def detect_case(stats, n):
    """
    Detects QuickSort case type (BEST, AVERAGE, WORST) based on:
        - Number of comparisons
        - Maximum recursion depth
    """
    nlogn = n * math.log2(max(n, 2))
    worst = n * n
    cmp = stats.comparisons
    if cmp <= 1.2 * nlogn:
        return "BEST CASE"
    elif cmp >= 0.4 * worst:
        return "WORST CASE"
    return "AVERAGE CASE"

# ==========================================
# 4️⃣ Interactive Sorting Menu
# ==========================================
def interactive_sort(books):
    if not books:
        books = load_books_csv("books.csv")
    while True:
        print("\n📌 Choose sorting property:")
        print("1 → bookID")
        print("2 → average_rating (Dual Role)")
        print("3 → ratings_count")
        print("4 → num_pages (Dual Role)")
        print("5 → text_reviews_count")
        print("Type 'exit' to quit.")

        choice = input("Your choice: ").strip().lower()
        if choice == "exit":
            print("👋 Exiting sorting menu.")
            break
        if choice not in {"1", "2", "3", "4", "5"}:
            print("⚠️ Invalid choice.")
            continue


        key = (
            "bookID" if choice == "1" else
            "average_rating" if choice == "2" else
            "ratings_count" if choice == "3" else
            "num_pages" if choice == "4" else
            "text_reviews_count"
        )

        # Dual Role for average_rating or num_pages
        if choice in {"2", "4"}:
              # ------------------------------
            # Role 1: First 5 books only
            # ------------------------------
            role1_books = books[:5]  # Take only first 5 books
            sorted_role1, stats_role1 = quicksort(role1_books, key)
            case_role1 = detect_case(stats_role1, len(sorted_role1))
            print(f"\n🔄 Role 1: QuickSort on first 5 books (Dual Role)")
            print("====== SORT RESULTS ======")
            print(f"🔍 Sorting Key: {key}")
            print(f"📊 Comparisons: {stats_role1.comparisons}")
            print(f"📏 Max Recursion Depth: {stats_role1.max_recursion_depth}")
            print(f"📌 Detected QuickSort Case: {case_role1}")
            print("📚 Sorted first 5 books:")
            for b in sorted_role1:
                print(f"{b['bookID']:>6} | {b['average_rating']:>4} | "
                      f"{b['ratings_count']:>6} | {b['num_pages']:>5} | "
                      f"{b['text_reviews_count']:>5} | {b['title']}")
                
           # ------------------------------
            # Role 2: Full dataset
            # ------------------------------
            sorted_full, stats_full = quicksort(books, key)
            case_full = detect_case(stats_full, len(sorted_full))
            print(f"\n🔄 Role 2: QuickSort on full dataset")
            print("====== SORT RESULTS ======")
            print(f"🔍 Sorting Key: {key}")
            print(f"📊 Comparisons: {stats_full.comparisons}")
            print(f"📏 Max Recursion Depth: {stats_full.max_recursion_depth}")
            print(f"📌 Detected QuickSort Case: {case_full}")
            print("📚 First 10 books after sorting:")
            for b in sorted_full[:10]:
                print(f"{b['bookID']:>6} | {b['average_rating']:>4} | "
                      f"{b['ratings_count']:>6} | {b['num_pages']:>5} | "
                      f"{b['text_reviews_count']:>5} | {b['title']}")
            continue

          # Normal sorting for other keys
        sorted_books, stats = quicksort(books, key)
        case = detect_case(stats, len(sorted_books))
        print("\n====== SORT RESULTS ======")
        print(f"🔍 Sorting Key: {key}")
        print(f"📊 Comparisons: {stats.comparisons}")
        print(f"📏 Max Recursion Depth: {stats.max_recursion_depth}")
        print(f"📌 Detected QuickSort Case: {case}\n")
        print("📚 First 10 books after sorting:")
        for b in sorted_books[:10]:
            print(f"{b['bookID']:>6} | {b['average_rating']:>4} | "
                  f"{b['ratings_count']:>6} | {b['num_pages']:>5} | "
                  f"{b['text_reviews_count']:>5} | {b['title']}")
            


# Red-Black Tree: Balanced BST with O(log n) Operations         
            
# ==========================================
# Red-Black Tree Classes 
# ==========================================
class RBNode:
    def __init__(self, book_id, title, authors, color='RED'):
        self.book_id = book_id
        self.title = title
        self.authors = authors
        self.color = color
        self.left = None
        self.right = None
        self.parent = None

class RedBlackTree:
    def __init__(self):
        self.NIL = RBNode(-1, "", "", 'BLACK')
        self.root = self.NIL
        self.search_comparisons = 0

    def insert(self, book_id, title, authors):
        new_node = RBNode(book_id, title, authors)
        new_node.left = self.NIL
        new_node.right = self.NIL
        new_node.parent = self.NIL
        y = self.NIL
        x = self.root
        while x != self.NIL:
            y = x
            if new_node.book_id < x.book_id:
                x = x.left
            else:
                x = x.right
        new_node.parent = y
        if y == self.NIL:
            self.root = new_node
        elif new_node.book_id < y.book_id:
            y.left = new_node
        else:
            y.right = new_node
        new_node.color = 'RED'
        self.insert_fixup(new_node)

    def insert_fixup(self, z):
        while z.parent.color == 'RED':
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                if y.color == 'RED':
                    z.parent.color = 'BLACK'
                    y.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self.left_rotate(z)
                    z.parent.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    self.right_rotate(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y.color == 'RED':
                    z.parent.color = 'BLACK'
                    y.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    z.parent.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    self.left_rotate(z.parent.parent)
            if z == self.root:
                break
        self.root.color = 'BLACK'

    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def right_rotate(self, y):
        x = y.left
        y.left = x.right
        if x.right != self.NIL:
            x.right.parent = y
        x.parent = y.parent
        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        x.right = y
        y.parent = x

    def search(self, book_id):
        self.search_comparisons = 0
        current = self.root
        while current != self.NIL:
            self.search_comparisons += 1
            if book_id == current.book_id:
                return current, self.search_comparisons
            elif book_id < current.book_id:
                current = current.left
            else:
                current = current.right
        return None, self.search_comparisons

    def _get_height(self, node):
        if node == self.NIL:
            return 0
        return 1 + max(self._get_height(node.left), self._get_height(node.right))

# ==========================================
# Interactive Search
# ==========================================
def interactive_search(books):
    if not books:
        books = load_books_csv('books.csv')

    tree = RedBlackTree()
    for book_id, title, authors in [(b['bookID'], b['title'], b['authors']) for b in books]:
        tree.insert(book_id, title, authors)

    root_id = tree.root.book_id

    while True:
        user_input = input("\nEnter Book ID to search ('quit' to exit): ").strip()
        if user_input.lower() == 'quit':
            break
        try:
            book_id = int(user_input)
            start_time = time.perf_counter()
            result, comparisons = tree.search(book_id)
            search_time = time.perf_counter() - start_time
            max_possible_comparisons = tree._get_height(tree.root)

            if result is None:
                case = "NOT FOUND CASE"
                complexity = "O(log n)"
            elif book_id == root_id:
                case = "BEST CASE"
                complexity = "O(1)"
            elif comparisons == max_possible_comparisons:
                case = "WORST CASE"
                complexity = "O(log n)"
            else:
                case = "AVERAGE CASE"
                complexity = "O(log n)"

           # Display results
            # Display results - BOOK DETAILS FIRST
            if result:
                display_title = result.title[:50] + "..." if len(result.title) > 50 else result.title
                print(f"\n📚 BOOK FOUND:")
                print(f"   ID: {result.book_id}")
                print(f"   Title: {display_title}")
                print(f"   Author: {result.authors}")
            else:
                print(f"\n❌ BOOK NOT FOUND: ID {book_id}")

            # Then show the performance analysis
            print(f"\n📊 PERFORMANCE ANALYSIS:")
            print(f"   Case: {case}")
            print(f"   Complexity: {complexity}")
            print(f"   Time: {search_time * 1000:.6f} ms")
            print(f"   Comparisons: {comparisons}")
                
        except ValueError:
            print("❌ Please enter a valid number")

# ==========================================
# Main Menu
# ==========================================
if __name__ == "__main__":
    sys.setrecursionlimit(10**6)
    books = load_books_csv("books.csv")
    if not books:
        # fallback sample data
        books = [{'bookID':i,'title':f'Book {i}','authors':f'Author {i%50}','average_rating':3.5,'ratings_count':100,'num_pages':200,'text_reviews_count':10} for i in range(100)]

    while True:
        print("\nSelect operation:")
        print("1 → Sort books (QuickSort)")
        print("2 → Search books (Red-Black Tree)")
        print("Type 'exit' to quit.")
        choice = input("Your choice: ").strip().lower()
        if choice == 'exit':
            break
        elif choice == '1':
            interactive_sort(books)
        elif choice == '2':
            interactive_search(books)
        else:
            print("⚠️ Invalid choice")
