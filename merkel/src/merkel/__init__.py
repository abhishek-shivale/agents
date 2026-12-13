from merkel.markel import MerKleTree


def mixmerkletree() -> None:
    elems = ["GeeksforGeeks", "A", "Computer",
             "Science", "Portal", "For", "Geeks"]
    print("Inputs: ")
    print(*elems, sep=" | ")
    print("")
    mtree = MerKleTree(elems)
    print("Root Hash: "+mtree.getRootHash()+"\n")
    mtree.printTree()



def main() -> None:
    mixmerkletree()