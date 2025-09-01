# sanitize_logs.py
Loglarda e-posta, IP (v4/v6), MAC adresi ve kullanıcı adlarını sansürler.

## Kullanım
```bash
python3 sanitize_logs.py [--keep root,daemon] [--stats] dosya.log > dosya.sanitized.log
cat /var/log/audit/audit.log | python3 sanitize_logs.py --keep root,daemon,kali --stats > audit.sanitized.log
