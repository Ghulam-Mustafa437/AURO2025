# 🔍 WHERE TO FIND "Reopen in Container" in VS Code

## Method 1: Automatic Notification (EASIEST)

When you open the AURO2025 folder in VS Code, you should see a **blue notification popup** in the bottom-right corner:

```
┌─────────────────────────────────────────────────────────┐
│  Folder contains a Dev Container configuration file.   │
│                                                         │
│  [Reopen in Container]  [Open Folder Locally]         │
└─────────────────────────────────────────────────────────┘
```

**→ Click the "Reopen in Container" button**

---

## Method 2: Command Palette (RELIABLE)

If you don't see the notification:

### **Step 1:** Open Command Palette

**Windows/Linux:** Press `Ctrl + Shift + P`  
**Mac:** Press `Cmd + Shift + P`

Or click: **View → Command Palette**

### **Step 2:** Type and Select

Type: `reopen`

You'll see options like:
```
> Dev Containers: Reopen in Container
> Dev Containers: Rebuild and Reopen in Container
> Dev Containers: Reopen Folder Locally
```

**→ Click "Dev Containers: Reopen in Container"**

---

## Method 3: Bottom-Left Corner Button

Look at the **BOTTOM-LEFT corner** of VS Code window:

You should see a button that looks like:
```
><  or  ><  (blue/green icon)
```

### **Step 1:** Click this button

It opens a menu at the top with options:
```
> Reopen in Container
> Reopen Folder Locally
> Open Configuration File
```

**→ Select "Reopen in Container"**

---

## Method 4: Status Bar (When Already Open)

If you already have the folder open:

1. Look at **bottom-left status bar**
2. You might see text like: `WSL: Ubuntu` or just `><`
3. Click it
4. Select: **"Reopen in Container"**

---

## 🎯 COMPLETE STEP-BY-STEP PROCESS

### **Before You Start:**

✅ Docker Desktop is installed and **RUNNING** (check system tray)  
✅ VS Code is installed  
✅ "Dev Containers" extension is installed in VS Code  

**To install Dev Containers extension:**
1. Open VS Code
2. Click Extensions icon on left sidebar (or press `Ctrl+Shift+X`)
3. Search: `Dev Containers`
4. Install: **"Dev Containers"** by Microsoft
5. Restart VS Code

---

### **Opening the Project:**

#### **Step 1: Open Folder**
- **File → Open Folder...**
- Navigate to: `f:\Personal\Sunjhu Projects\AURO2025`
- Click **"Select Folder"**

#### **Step 2: Wait for Notification**
- VS Code scans folder
- Finds `.devcontainer/devcontainer.json`
- Shows notification: **"Folder contains a Dev Container configuration file"**

#### **Step 3: Click "Reopen in Container"**
- In the blue notification popup
- Or use Command Palette (`Ctrl+Shift+P` → type "reopen")

#### **Step 4: Wait for Setup** (5-10 minutes first time)
You'll see progress indicators:
```
Starting Dev Container...
Pulling image...
Building container...
Configuring container...
Starting services...
```

**Bottom-left corner will change from:**
```
><  →  Dev Container: auro-vnc
```

#### **Step 5: Verify You're Inside**
Open a terminal in VS Code (`Ctrl+` ` or Terminal → New Terminal`)

You should see:
```bash
ubuntu@1a2b3c4d5e6f:/workspaces/AURO2025$
```

**Not this:**
```powershell
PS F:\Personal\Sunjhu Projects\AURO2025>
```

---

## 🚨 TROUBLESHOOTING

### ❌ "I don't see any notification"

**Solution 1:** Use Command Palette
- Press `Ctrl+Shift+P`
- Type: `reopen`
- Select: "Dev Containers: Reopen in Container"

**Solution 2:** Check if extension is installed
- Extensions sidebar (`Ctrl+Shift+X`)
- Search: "Dev Containers"
- If not installed, install it
- Restart VS Code

**Solution 3:** Manually trigger
- Click bottom-left `><` button
- Select "Reopen in Container"

---

### ❌ "Docker is not running" error

**Solution:**
1. Open Docker Desktop application
2. Wait for it to fully start (whale icon should be steady, not animated)
3. Try again in VS Code

---

### ❌ "Cannot connect to Docker daemon"

**Solution:**
1. Check Docker Desktop is running
2. Restart Docker Desktop
3. Restart VS Code
4. Try again

---

### ❌ Button says "Remote" not "Dev Container"

**Possible reasons:**
- You're in a remote SSH session
- You're in WSL
- Click it anyway and look for "Reopen in Container" option

---

### ❌ "Image pull failed" or timeout

**Solution:**
1. Check internet connection
2. Image is ~2-3 GB, needs good connection
3. Wait patiently (can take 10-15 min on slow connection)
4. If it fails, try: Command Palette → "Dev Containers: Rebuild Container"

---

## 📸 WHAT YOU'RE LOOKING FOR (Visual Reference)

### **Notification Popup:**
```
┌──────────────────────────────────────────────────┐
│ ℹ️  Folder contains a Dev Container              │
│     configuration file.                          │
│                                                  │
│     [Reopen in Container]  [Open Locally]       │
└──────────────────────────────────────────────────┘
```

### **Command Palette:**
```
> Dev Containers: Reopen in Container              ← This one!
> Dev Containers: Rebuild and Reopen in Container
> Dev Containers: Open Container Configuration File
> Dev Containers: Reopen Folder Locally
```

### **Bottom-Left Button:**
```
Before:  ><
         │
         └─── Click this!

After:   Dev Container: auro-vnc  ✅
         │
         └─── Now you're inside container!
```

---

## ✅ CONFIRMATION YOU'RE IN THE CONTAINER

### **Visual Indicators:**

1. **Bottom-left corner shows:**
   ```
   Dev Container: auro-vnc
   ```

2. **Terminal prompt shows:**
   ```bash
   ubuntu@xxxxxxxxxxxx:/workspaces/AURO2025$
   ```
   (Not `PS F:\...>`)

3. **File paths start with:**
   ```
   /workspaces/AURO2025/
   ```
   (Not `F:\Personal\...`)

### **Test Commands:**

```bash
# Check ROS2 is available
ros2 --version
# Should show: ros2 cli version: 0.xx.x

# Check Python
python3 --version
# Should show: Python 3.10.x

# Check you're in Linux
uname -a
# Should show: Linux
```

---

## 🎯 QUICK CHECKLIST

- [ ] Docker Desktop installed
- [ ] Docker Desktop is **RUNNING** (check system tray)
- [ ] VS Code installed
- [ ] Dev Containers extension installed in VS Code
- [ ] Opened folder: `f:\Personal\Sunjhu Projects\AURO2025`
- [ ] Saw notification OR used Command Palette
- [ ] Clicked "Reopen in Container"
- [ ] Waited 5-10 minutes for first-time setup
- [ ] Bottom-left shows: "Dev Container: auro-vnc"
- [ ] Terminal shows: `ubuntu@...:/workspaces/AURO2025$`

**If all checked → You're successfully in the Dev Container!** 🎉

---

## 📝 SUMMARY

**EASIEST WAY:**
1. Open folder in VS Code
2. Look for blue notification in bottom-right
3. Click "Reopen in Container"
4. Wait for setup
5. Done!

**IF NO NOTIFICATION:**
1. Press `Ctrl+Shift+P`
2. Type: `reopen`
3. Click: "Dev Containers: Reopen in Container"
4. Wait for setup
5. Done!

**Still stuck?** Check [TESTING_GUIDE.md](TESTING_GUIDE.md) for more details.
