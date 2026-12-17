import java.util.Scanner;

public class BTreeDemo {
    static final int T = 3;                      // minimum degree

    static class Node {
        int n;
        int[] key = new int[2 * T - 1];
        Node[] child = new Node[2 * T];
        boolean leaf = true;
    }

    static Node root = new Node();

    static boolean search(Node x, int k) {
        int i = 0;
        while (i < x.n && k > x.key[i]) i++;
        if (i < x.n && k == x.key[i]) return true;
        return !x.leaf && search(x.child[i], k);
    }

    static void splitChild(Node parent, int i) {
        Node full = parent.child[i], right = new Node();
        right.leaf = full.leaf;
        right.n = T - 1;
        System.arraycopy(full.key, T, right.key, 0, T - 1);
        if (!full.leaf) System.arraycopy(full.child, T, right.child, 0, T);
        full.n = T - 1;
        for (int j = parent.n; j > i; j--) {
            parent.key[j] = parent.key[j - 1];
            parent.child[j + 1] = parent.child[j];
        }
        parent.key[i] = full.key[T - 1];
        parent.child[i + 1] = right;
        parent.n++;
    }

    static void insert(int k) {
        if (root.n == 2 * T - 1) {               // grow in height
            Node s = new Node();
            s.leaf = false;
            s.child[0] = root;
            root = s;
            splitChild(s, 0);
        }
        Node x = root;
        while (!x.leaf) {
            int i = 0;
            while (i < x.n && k > x.key[i]) i++;
            if (x.child[i].n == 2 * T - 1) {
                splitChild(x, i);
                if (k > x.key[i]) i++;
            }
            x = x.child[i];
        }
        int i = x.n - 1;
        while (i >= 0 && x.key[i] > k) { x.key[i + 1] = x.key[i]; i--; }
        x.key[i + 1] = k;
        x.n++;
    }

    static void print(Node x, int level) {
        System.out.print("  ".repeat(level) + "Level " + level + ": [");
        for (int i = 0; i < x.n; i++) System.out.print((i > 0 ? " " : "") + x.key[i]);
        System.out.println("]");
        if (!x.leaf)
            for (int i = 0; i <= x.n; i++) print(x.child[i], level + 1);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("Enter number of keys: ");
        int n = in.nextInt();
        System.out.print("Enter distinct keys: ");
        for (int i = 0; i < n; i++) insert(in.nextInt());
        System.out.println("B-tree (minimum degree " + T + "):");
        print(root, 0);
        System.out.print("Enter number of searches: ");
        int q = in.nextInt();
        while (q-- > 0) {
            System.out.print("Search key: ");
            int k = in.nextInt();
            System.out.println(k + (search(root, k) ? " found" : " not found"));
        }
    }
}
