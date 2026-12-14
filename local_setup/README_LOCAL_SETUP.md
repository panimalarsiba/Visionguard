# Local setup — copy of the live ~/frigate project (sanitized)

This folder is a clean copy of the working local Frigate + Mosquitto setup.
Passwords are removed. You must set your own before first start.

## Files

- `docker-compose.yml` — current live compose (Frigate + Mosquitto, ports 8971, 1883, restream on localhost only).
- `config/config.yml.example` — live Frigate config with the MQTT password replaced by `CHANGE_ME_STRONG_PASSWORD`.
- `mosquitto/config/mosquitto.conf` — live broker config (login required, ACL on).
- `mosquitto/config/aclfile` — user `frigate` may use `frigate/#` only.
- `mosquitto/config/passwd.example` — example only. Never commit the real `passwd` file.
- `media/lab/*.mp4` — test clips used by the cameras in the config.

## Use it on a new machine

1. Copy this whole `local_setup/` folder to the new machine, e.g. `~/frigate`.
2. Make the real MQTT password file:

   ```bash
   mosquitto_passwd -c mosquitto/config/passwd frigate
   ```

   Use a strong password. Set owner to the mosquitto user and mode 600 if needed.
3. Copy the example config and set the same password:

   ```bash
   cp config/config.yml.example config/config.yml
   # edit mqtt.password in config/config.yml
   ```
4. Start:

   ```bash
   docker compose up -d
   ```
5. Wait 30 seconds. Open http://localhost:8971. First start asks you to make the admin login. Then check the 5 lab cameras.

## Notes

- The Frigate admin password is NOT in `config.yml`. Frigate stores it on first setup (hashed, in the database / jwt secret). Make a new one on the new machine.
- Never commit: `config/.jwt_secret`, `config/frigate.db*`, `mosquitto/config/passwd`, recordings or clips. The `.gitignore` in this folder blocks them.
- Known quirk kept faithful to the live file: `flash_cam` input points to `person.mp4`, not `flash.mp4`. Change the `path:` line if you want the lightning clip.
- Live-only folders are not copied: `config.broken/`, `*.bak` files, `media/recordings`, `media/clips` (354 MB of runtime video).
