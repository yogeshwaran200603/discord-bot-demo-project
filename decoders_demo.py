import os
import sys
import time
import random
import threading
import queue
import hashlib
import tkinter as tk
from tkinter import messagebox, filedialog
from tkinter import ttk


"""
DECODERS - Safe Security Awareness Demo (Tkinter)

This file provides an educational simulation only. It does NOT perform any real
token theft, network abuse, or destructive actions. Any files written by this
program contain simulated data only and require explicit user action.
"""


def demonstrate_token_encryption(text_widget):
    fake_token = "NTg2...SIMULATED_TOKEN...XYZ"
    encrypted = hashlib.sha256(fake_token.encode()).hexdigest()
    text_widget.insert(tk.END, "TOKEN ENCRYPTION DEMONSTRATION\n")
    text_widget.insert(tk.END, f"Simulated token: {fake_token}\n")
    text_widget.insert(tk.END, f"Simulated stored form (hash): {encrypted[:64]}...\n")
    text_widget.insert(tk.END, "Decryption requires OS-level secrets (DPAPI/Keychain) - simulation only.\n\n")


def interactive_scam_demo(text_widget):
    steps = [
        ("Find 'working token grabber' on sketchy forum", 20),
        ("Download 'TokenGrabberV3.zip' with password", 10),
        ("Password is 'grabber123' (forum post says)", 0),
        ("File contains suspicious .exe", 50),
        ("Windows Defender blocks it", 100),
        ("Disable antivirus 'for it to work'", 30),
        ("Run executable anyway", 80),
        ("Program asks for activation key ($30)", 20),
        ("Pay for 'premium version' ($50 more)", 10),
        ("Finally runs... steals YOUR tokens instead", 100),
        ("Discord account gets hacked", 100),
        ("Try to recover account", 0),
    ]

    money_lost = 0
    text_widget.insert(tk.END, "INTERACTIVE SCAM DEMONSTRATION\n")
    for step, cost in steps:
        text_widget.insert(tk.END, f" - {step}\n")
        if cost > 0:
            money_lost += cost
            text_widget.insert(tk.END, f"   Lost ${cost} | Total: ${money_lost}\n")
        text_widget.update()
        time.sleep(0.08)
    text_widget.insert(tk.END, f"FINAL RESULT: Lost ${money_lost} AND got your account stolen (simulation)\n\n")


def create_security_demo_tool(text_widget):
    def xor_encrypt(text, key):
        return "".join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))

    message = "Security is important!"
    key = "secret123"
    encrypted = xor_encrypt(message, key)
    decrypted = xor_encrypt(encrypted, key)

    text_widget.insert(tk.END, "SIMPLE ENCRYPTION DEMO\n")
    text_widget.insert(tk.END, f" Original: {message}\n")
    text_widget.insert(tk.END, f" Key: {key}\n")
    text_widget.insert(tk.END, f" Encrypted (hex): {encrypted.encode().hex()}\n")
    text_widget.insert(tk.END, f" Decrypted: {decrypted}\n\n")

    text_widget.insert(tk.END, "PASSWORD STRENGTH CHECKER (examples)\n")
    passwords = ["password123", "P@ssw0rd!", "qwerty", "MySecurePass123!"]
    for pwd in passwords:
        strength = len(pwd) * 4
        if any(c.isupper() for c in pwd):
            strength += 10
        if any(c.isdigit() for c in pwd):
            strength += 10
        if any(c in "!@#$%^&*()" for c in pwd):
            strength += 20
        strength = min(strength, 100)
        bar = "█" * (strength // 5)
        text_widget.insert(tk.END, f" {pwd:20} [{bar:20}] {strength}%\n")
    text_widget.insert(tk.END, "\n")


def run_simulated_grabber(parent):
    """Open a window showing an illustrative image and ask where to store simulated tokens."""
    popup = tk.Toplevel(parent)
    popup.title("Discord Token Grabber (Simulation)")
    popup.geometry("560x620")

    lbl = tk.Label(popup, text="This is a SIMULATION only — no real data is accessed.", fg="red")
    lbl.pack(pady=6)

    # Simple illustrative 'image' drawn on Canvas
    canvas = tk.Canvas(popup, width=520, height=240, bg="#222")
    canvas.create_rectangle(10, 10, 510, 230, outline="#00ff00")
    canvas.create_text(260, 120, text="[Simulated Token Grabber Illustration]", fill="#00ff00")
    canvas.pack(pady=6)

    def store_simulated_tokens():
        folder = filedialog.askdirectory(title="Choose where to store SIMULATED tokens")
        if not folder:
            messagebox.showinfo("Cancelled", "No folder selected. Operation cancelled.")
            return
        # Write simulated tokens only
        tokens = [
            "SIMULATED_TOKEN_1: abcdefghijklmnopqrstuvwxyz",
            "SIMULATED_TOKEN_2: 1234567890SIMULATED",
        ]
        out_path = os.path.join(folder, "simulated_tokens.txt")
        try:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write("# SIMULATED tokens - used for demo only\n")
                for t in tokens:
                    f.write(t + "\n")
            messagebox.showinfo("Done", f"Wrote simulated tokens to:\n{out_path}")
        except Exception as exc:
            messagebox.showerror("Error", f"Could not write file: {exc}")

    btn_save = tk.Button(popup, text="Store SIMULATED tokens (choose folder)", command=store_simulated_tokens)
    btn_save.pack(pady=8)

    info = tk.Label(popup, text="Note: This action writes ONLY simulated token strings for educational demonstration.")
    info.pack(pady=6)

    # Real-time simulation controls
    sim_frame = tk.Frame(popup)
    sim_frame.pack(fill=tk.X, pady=6, padx=6)

    lbl_speed = tk.Label(sim_frame, text="Simulation speed:")
    lbl_speed.grid(row=0, column=0, padx=4, sticky=tk.W)
    speed_var = tk.DoubleVar(value=1.0)
    speed_slider = tk.Scale(sim_frame, variable=speed_var, from_=0.1, to=2.0, resolution=0.1, orient=tk.HORIZONTAL)
    speed_slider.grid(row=0, column=1, padx=4, sticky=tk.EW)
    sim_frame.columnconfigure(1, weight=1)

    # Live log area
    log = tk.Text(popup, height=10, wrap=tk.WORD)
    log.pack(expand=False, fill=tk.X, padx=6, pady=4)

    # Progress bar
    progress = ttk.Progressbar(popup, length=520, mode="determinate")
    progress.pack(pady=4, padx=6)

    # Worker thread and communication
    q = queue.Queue()
    worker_stop = threading.Event()

    def worker():
        steps = [
            "Open malicious page (simulation)",
            "Attempt to access local storage (simulation)",
            "Try file:// access (simulation)",
            "Attempt to read LevelDB (simulation)",
            "Attempt decryption (simulation)",
            "Transmit token to attacker (simulation)",
        ]
        total = len(steps)
        i = 0
        while not worker_stop.is_set() and i < total:
            delay = max(0.02, 0.6 / max(0.1, speed_var.get()))
            time.sleep(delay)
            success = random.random() < 0.1
            status = "Success (simulated)" if success else "Failed (simulated)"
            msg = f"{steps[i]} - {status}"
            q.put((i + 1, total, msg))
            i += 1
        q.put(("done", None, "Simulation finished (simulated)."))

    worker_thread = None

    def start_sim():
        nonlocal worker_thread
        if worker_thread and worker_thread.is_alive():
            messagebox.showinfo("Running", "Simulation already running.")
            return
        log.delete("1.0", tk.END)
        progress["value"] = 0
        worker_stop.clear()
        worker_thread = threading.Thread(target=worker, daemon=True)
        worker_thread.start()
        popup.after(100, poll_queue)

    def stop_sim():
        worker_stop.set()

    def poll_queue():
        try:
            while True:
                item = q.get_nowait()
                if item[0] == "done":
                    log.insert(tk.END, item[2] + "\n")
                    progress["value"] = 100
                else:
                    idx, total, msg = item
                    pct = int((idx / total) * 100)
                    progress["value"] = pct
                    log.insert(tk.END, msg + "\n")
                log.see(tk.END)
        except queue.Empty:
            pass
        if worker_thread and worker_thread.is_alive():
            popup.after(150, poll_queue)

    btn_start = tk.Button(popup, text="Start Real-time Simulation", command=start_sim)
    btn_start.pack(pady=4)
    btn_stop = tk.Button(popup, text="Stop Simulation", command=stop_sim)
    btn_stop.pack(pady=2)


def on_run_clicked(root):
    resp = messagebox.askyesno("Run Demo?", "Open DECODERS demo?\n(Simulation only — not malicious)")
    if not resp:
        return
    menu = tk.Toplevel(root)
    menu.title("DECODERS - Menu")
    menu.geometry("420x260")

    header = tk.Label(menu, text="DECODERS - Choose an option (SIMULATION)", font=(None, 12, "bold"))
    header.pack(pady=8)

    btn1 = tk.Button(menu, text="1. Discord token grabber (Simulation)", width=36, command=lambda: run_simulated_grabber(menu))
    btn1.pack(pady=6)

    def show_nuker_info():
        info_win = tk.Toplevel(menu)
        info_win.title("Discord Nuker (Simulation)")
        info_win.geometry("520x380")
        txt = tk.Text(info_win, wrap=tk.WORD)
        txt.pack(expand=True, fill=tk.BOTH)
        txt.insert(tk.END, "ATTENTION: 'Nuker' functionality is malicious. This program will NOT implement it.\n\n")
        txt.insert(tk.END, "Instead, here is a safety explanation and a simulated demonstration of how such scams try to trick users:\n\n")
        interactive_scam_demo(txt)
        txt.insert(tk.END, "\nAlways avoid tools advertised to damage other accounts or servers.\n")

    btn2 = tk.Button(menu, text="2. Discord nuker (Simulation / safety info)", width=36, command=show_nuker_info)
    btn2.pack(pady=6)

    def open_more_tools():
        tools_win = tk.Toplevel(menu)
        tools_win.title("More security demos")
        tools_win.geometry("620x420")
        txt = tk.Text(tools_win)
        txt.pack(expand=True, fill=tk.BOTH)
        demonstrate_token_encryption(txt)
        create_security_demo_tool(txt)

    btn_more = tk.Button(menu, text="More security demos", width=36, command=open_more_tools)
    btn_more.pack(pady=10)


def build_gui():
    root = tk.Tk()
    root.title("DECODERS")
    root.geometry("520x320")

    lbl_title = tk.Label(root, text="DECODERS", font=(None, 20, "bold"))
    lbl_title.pack(pady=8)
    lbl_by = tk.Label(root, text="Created by SJ", font=(None, 10))
    lbl_by.pack(pady=4)

    desc = tk.Label(root, text="This is an educational security demo. It does NOT perform real token theft.")
    desc.pack(pady=6)

    btn_run = tk.Button(root, text="Run Demo", width=20, height=2, command=lambda: on_run_clicked(root))
    btn_run.pack(pady=12)

    footer = tk.Label(root, text="Use this tool to learn; never run or distribute real malware.")
    footer.pack(side=tk.BOTTOM, pady=8)

    root.mainloop()


if __name__ == "__main__":
    try:
        build_gui()
    except KeyboardInterrupt:
        print("Demo interrupted.")
        sys.exit(0)

