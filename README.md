# radarrtrim

## Description
A python script written to help automate removal of watched movies from both Radarr and Plex

## Installation

### Requirements
Simply install the requirements from the `requirements.txt` file using the following command:
```
python3 -m pip install -r requirements.txt
```

### Config
Configuration comes from environment variables:
- `PLEX_BASE_URL`: your plex url, e.g. `http://192.168.1.1:32400`
- `PLEX_TOKEN`: your plex auth token. See [this article](https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/)
- `RADARR_IP`: e.g. `192.168.1.1`
- `RADARR_API_KEY`: your radarr api key
- `RADARR_PORT`: optional, defaults to `7878`
- `RADARR_API_PATH`: optional, defaults to `/api/v3`
- `DRY_RUN`: optional, set to `1` to list what would be removed without removing anything

### systemd (optional)
If you want to run this on a daily schedule, you'll need to:
1. Edit `radarrtrim.service` in the `systemd` directory and change `ExecStart` to point to the location of the script and the `User` and `Group` to the user and group you want to run the script with.
2. Copy the `radarrtrim.timer` and `radarrtrim.service` files from the `systemd` directory to `/etc/systemd/system/`
3. Reload the systemd daemons with:
   ```
   sudo systemctl daemon-reload
   ```
4. Enable the service:
   ```
   sudo systemctl enable radarrtrim
   ```
5. Run the service:
   ```
   sudo systemctl start radarrtrim
   ```

## Usage
Run it with the following command:
```
python3 run.py
```
