# REXOR-RE1 – Analysis Report

## 1. Objective

Reverse engineer the `rexor` executable from `REXOR-RE1.zip`, understand how it encrypts files, and decrypt `flag.REXOR`.

## 2. Safety notice

The archive may contain malicious ransomware. Use a sandbox and take a snapshot before downloading it. This analysis was performed on a REMnux VM.

- **Zip password:** `infected`
- Extract into an empty, dedicated folder only. As shown in section 4.1, the sample iterates over the files in its current directory.

See the README for the full list of conditions for opening the zip.

## 3. Sample overview

After unzipping, two files appear: `flag.REXOR` and `rexor`. The `file` command identifies them as:

- `rexor`: ELF 64-bit LSB PIE executable, x86-64, dynamically linked, **not stripped**
- `flag.REXOR`: `data`

![Unzip and file output](images/01-unzip-and-file.png)

After extraction, the folder contains the archive, `flag.REXOR` and `rexor`:

![Directory listing](images/05-encrypted-file-listing.png)

Ghidra was then started to analyze `rexor`.

## 4. Static analysis (Ghidra)

### 4.1 `main`

The `main` function contains an `encrypt` function call and a `tag_file` function call, both applied inside a loop that reads directory entries.

![Ghidra main](images/02-ghidra-main.png)

### 4.2 `encrypt`

The executable reads each byte of a file (`uVar1`) and XORs it with the hex value `0x55`, writing the result back to the file:

```c
fputc(uVar1 ^ 0x55, __stream);
```

![Ghidra encrypt](images/03-ghidra-encrypt.png)

### 4.3 `tag_file`

`tag_file` contains the string `.REXOR`, which matches the extension of the file found in the unzipped archive. This indicates that `flag.REXOR` is the encrypted file.

![Ghidra tag_file](images/04-ghidra-tag_file.png)

## 5. Findings

| # | Finding |
|---|---|
| 1 | `main` contains an `encrypt` call and a `tag_file` call. |
| 2 | `encrypt` XORs every byte it reads with `0x55`. |
| 3 | `tag_file` uses the `.REXOR` tag, matching `flag.REXOR` in the archive. |
| 4 | `flag.REXOR` is therefore very likely the encrypted file. |
| 5 | XOR is symmetric, so applying `0x55` again restores the original data. |

## 6. Decryption

A Python decryptor reads `flag.REXOR`, XORs every byte with `0x55` and writes the output to a file named `decrypted`:

![Decryptor script](images/06-decryptor-script.png)

Source: [`decryptor.py`](decryptor.py)

## 7. Result

After running `python3 decryptor.py`, the `file` command reports the `decrypted` file as **ASCII text**, which confirms that the key is correct. Its content shows the flag:

![Decrypted output](images/07-decrypted-flag.png)

The message reads: *"Silly hackers thought XOR is a strong encryption! Here is your flag: REXCOR-RE1-XOR55"* (flag as shown in the screenshot).

## 8. Conclusion

The sample encrypts files with a single-byte XOR using the fixed key `0x55` and marks them with the `.REXOR` extension. Because the key is hard-coded in the binary and XOR is reversible, the encrypted file can be recovered easily once the routine is found in Ghidra.
