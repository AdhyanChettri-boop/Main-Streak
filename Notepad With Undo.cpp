#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <stack>

using namespace std;

enum Kind { INSERT, ERASE };

struct Edit {
    Kind kind;
    int index;
    string text;
};

vector<string> lines;
stack<Edit> undoStack;
stack<Edit> redoStack;

void show() {
    if (lines.empty()) {
        cout << "  (empty)\n";
        return;
    }
    for (int i = 0; i < (int)lines.size(); i++)
        cout << "  " << i + 1 << " | " << lines[i] << "\n";
}

void applyInsert(int index, const string& text) {
    if (index < 0) index = 0;
    if (index > (int)lines.size()) index = (int)lines.size();
    lines.insert(lines.begin() + index, text);
}

void applyErase(int index) {
    if (index < 0 || index >= (int)lines.size()) return;
    lines.erase(lines.begin() + index);
}

void doInsert(const string& text) {
    int index = (int)lines.size();
    applyInsert(index, text);
    undoStack.push({INSERT, index, text});
    while (!redoStack.empty()) redoStack.pop();
}

void doErase(int index) {
    if (index < 0 || index >= (int)lines.size()) {
        cout << "  No line with that number.\n";
        return;
    }
    string text = lines[index];
    applyErase(index);
    undoStack.push({ERASE, index, text});
    while (!redoStack.empty()) redoStack.pop();
}

void undo() {
    if (undoStack.empty()) {
        cout << "  Nothing to undo.\n";
        return;
    }
    Edit e = undoStack.top();
    undoStack.pop();
    if (e.kind == INSERT) applyErase(e.index);
    else applyInsert(e.index, e.text);
    redoStack.push(e);
    cout << "  Undid the last edit.\n";
}

void redo() {
    if (redoStack.empty()) {
        cout << "  Nothing to redo.\n";
        return;
    }
    Edit e = redoStack.top();
    redoStack.pop();
    if (e.kind == INSERT) applyInsert(e.index, e.text);
    else applyErase(e.index);
    undoStack.push(e);
    cout << "  Redid the edit.\n";
}

void save() {
    cout << "  Save as: ";
    string name;
    cin >> name;
    cin.ignore(10000, '\n');
    ofstream out(name);
    if (!out) {
        cout << "  Could not write that file.\n";
        return;
    }
    for (const string& line : lines) out << line << "\n";
    cout << "  Wrote " << lines.size() << " lines to " << name << ".\n";
}

void load() {
    cout << "  Open file: ";
    string name;
    cin >> name;
    cin.ignore(10000, '\n');
    ifstream in(name);
    if (!in) {
        cout << "  Could not open that file.\n";
        return;
    }
    lines.clear();
    while (!undoStack.empty()) undoStack.pop();
    while (!redoStack.empty()) redoStack.pop();
    string line;
    while (getline(in, line)) lines.push_back(line);
    cout << "  Loaded " << lines.size() << " lines. Undo history was cleared.\n";
}

int main() {
    cout << "\n  NOTEPAD\n";
    cout << "  add a line, delete one, undo, redo, save. Same model as a text editor.\n";
    while (true) {
        cout << "\n  show | add | del | undo | redo | open | save | quit\n> ";
        string cmd;
        if (!(cin >> cmd)) break;
        if (cmd == "quit" || cmd == "q") break;
        else if (cmd == "show") show();
        else if (cmd == "add") {
            cout << "  Line: ";
            string text;
            cin.ignore(10000, '\n');
            getline(cin, text);
            doInsert(text);
        } else if (cmd == "del") {
            cout << "  Line number: ";
            int n;
            cin >> n;
            doErase(n - 1);
        } else if (cmd == "undo") undo();
        else if (cmd == "redo") redo();
        else if (cmd == "open") load();
        else if (cmd == "save") save();
        else cout << "  Unknown command.\n";
    }
    return 0;
}
