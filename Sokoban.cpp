#include <iostream>
#include <string>
#include <vector>

using namespace std;

// # wall   . floor   @ player   $ crate   * goal
// + player on goal    X crate on goal
const vector<string> LEVEL = {
    "########",
    "#......#",
    "#.$....#",
    "#..$...#",
    "#...$..#",
    "#.*@*..#",
    "#..*...#",
    "########",
};

vector<string> mapState;
int px, py;
int moves = 0;

void load() {
    mapState = LEVEL;
    for (int r = 0; r < (int)mapState.size(); r++)
        for (int c = 0; c < (int)mapState[r].size(); c++)
            if (mapState[r][c] == '@' || mapState[r][c] == '+') {
                px = c;
                py = r;
            }
}

bool isGoal(int x, int y) {
    char original = LEVEL[y][x];
    return original == '*' || original == '+' || original == 'X';
}

bool isCrate(char ch) {
    return ch == '$' || ch == 'X';
}

void draw() {
    cout << "\n  SOKOBAN    moves " << moves << "\n\n";
    for (const string& row : mapState) cout << "  " << row << "\n";
    cout << "\n  wasd move    r restart    q quit\n";
    cout << "  Push every $ onto a *.\n";
}

bool won() {
    for (int r = 0; r < (int)LEVEL.size(); r++)
        for (int c = 0; c < (int)LEVEL[r].size(); c++) {
            char goal = LEVEL[r][c];
            if (goal == '*' || goal == '+' || goal == 'X')
                if (mapState[r][c] != 'X') return false;
        }
    return true;
}

void setPlayer(int x, int y) {
    char under = isGoal(px, py) ? '*' : '.';
    mapState[py][px] = under;
    px = x;
    py = y;
    mapState[py][px] = isGoal(px, py) ? '+' : '@';
}

bool tryMove(int dx, int dy) {
    int nx = px + dx, ny = py + dy;
    if (ny < 0 || nx < 0 || ny >= (int)mapState.size() || nx >= (int)mapState[ny].size())
        return false;
    char next = mapState[ny][nx];
    if (next == '#') return false;

    if (isCrate(next)) {
        int bx = nx + dx, by = ny + dy;
        if (by < 0 || bx < 0 || by >= (int)mapState.size() || bx >= (int)mapState[by].size())
            return false;
        char beyond = mapState[by][bx];
        if (beyond == '#' || isCrate(beyond)) return false;
        mapState[by][bx] = isGoal(bx, by) ? 'X' : '$';
        mapState[ny][nx] = isGoal(nx, ny) ? '*' : '.';
    }
    setPlayer(nx, ny);
    moves++;
    return true;
}

int main() {
    load();
    cout << "\n  Push the crates onto the goals.\n";
    while (true) {
        draw();
        if (won()) {
            cout << "\n  Cleared in " << moves << " moves.\n";
            break;
        }
        cout << "> ";
        char key;
        if (!(cin >> key)) break;
        if (key == 'q' || key == 'Q') break;
        if (key == 'r' || key == 'R') {
            load();
            moves = 0;
            continue;
        }
        if (key == 'w' || key == 'W') tryMove(0, -1);
        else if (key == 's' || key == 'S') tryMove(0, 1);
        else if (key == 'a' || key == 'A') tryMove(-1, 0);
        else if (key == 'd' || key == 'D') tryMove(1, 0);
        else cout << "  Use w a s d.\n";
    }
    return 0;
}
