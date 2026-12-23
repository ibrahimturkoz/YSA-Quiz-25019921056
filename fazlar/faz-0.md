# Faz 0: Hazırlık
Süre: 0-5 dk

1. `AGENTS.md` içindeki öğrenci bilgileri boşsa dur ve sor.
2. Kullanıcı github.com'da `YSA-Quiz-<OGRENCI_NO>` adlı **Public** ve **boş** repo açar.
3. Komutlar:
```
git init
git branch -M main
git remote add origin https://github.com/<GITHUB_KULLANICI>/YSA-Quiz-<OGRENCI_NO>.git
```
4. `.gitignore` dosyasını ilk commit'ten önce oluştur:
```
.venv/
__pycache__/
.ipynb_checkpoints/
.env
*.key
```
İlk push `git push -u origin main` olmalı. Giriş tarayıcıdan yapılır.
Commit kimlik hatasında `git config user.name` ve `git config user.email` ayarlanır (GitHub `noreply` adresi kullanılabilir).

## Kontrol
- [x] Repo Public ve adı doğru
- [x] `git remote -v` doğru adresi gösteriyor

## Kapanış
Kontroller geçince kutuları `[x]` yap, sonra (push için onay iste):
```
git add .gitignore AGENTS.md ROADMAP.md TEKNOLOJILER.md fazlar fazlar/faz-0.md
git commit -m "faz-0: Hazırlık"
git push
```
