from inventory import add_item
from SaveSystem import save_game

def path_b(state):
    state.scene = "path_b"
    save_game(state)
    print("\nBold choice...with the cell door open, you call out in hopes that another cellmate may answer.\n\nA voice murmuring behind you, a short figure introduces himself as George.\nHe tells you he's been planning this escape for months.\n\nIf there's any way around this, George might be the key.")
    #print()
    #print()
