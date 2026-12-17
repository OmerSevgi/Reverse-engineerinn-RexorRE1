# REXOR-RE1 – Reverse Engineering Write-up

A short reverse engineering exercise: a small Linux ELF "ransomware" sample (`rexor`) is analyzed with Ghidra, its encryption routine is identified, and the encrypted `flag.REXOR` file is recovered with a Python decryptor.

## Summary

| Item | Finding |
|---|---|
| Sample | `REXOR-RE1.zip` → `rexor` (ELF 64-bit, x86-64, not stripped) + `flag.REXOR` |
| Encryption | Single-byte XOR with key `0x55` |
| Marker | Appends the `.REXOR` extension (`tag_file`) |
| Recovery | XOR every byte again with `0x55` (`decryptor.py`) |
| Result | `flag.REXOR` decrypts to ASCII text containing the flag |

## Files

- [`REPORT.md`](REPORT.md) – full analysis with screenshots
- [`decryptor.py`](decryptor.py) – decryptor script
- [`images/`](images/) – screenshots used in the report

## ⚠️ When and where the zip may be opened

The archive contains a sample that behaves like ransomware. Open it **only** if all of the following are true:

1. You are working inside an **isolated analysis VM** (this write-up used REMnux), never on your host or a work machine.
2. You took a **snapshot** of the VM **before** downloading and extracting the sample, so you can roll back.
3. The VM has **no access to sensitive data or shared folders**, and preferably no network (or host-only).
4. You extract and analyze it in an **empty, dedicated folder**. `main()` walks the current directory (`opendir(".")`), so running `rexor` would encrypt the files next to it.
5. You do **static analysis only** (Ghidra) unless you deliberately want to execute the sample inside the sandbox.

**Zip password:** `infected` (the common convention for malware samples).

## Sample source

The sample used in this exercise can be downloaded from:
https://ln5.sync.com/dl/8a692bf30#9cwn396a-yfe85j6u-8hfj95ss-d9ma6z4k

⚠️ The archive may contain malicious ransomware. Download and open it only inside an isolated VM with a snapshot (see the conditions above). Zip password: `infected`. The link is a third-party source and may become unavailable over time.
