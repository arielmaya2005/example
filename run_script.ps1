
write-host "=================================="
write-host "Creating Virtual Enviroment....."
write-host "=================================="
py -m venv .venv
.venv/Scripts/Activate.ps1

write-host "OK✅"

write-host "=================================="
write-host "Installing reqiurements....."
write-host "=================================="
pip install -r requirements.txt

write-host "OK✅"

write-host "=================================="
write-host "Starting Docker Engine & Container....."
write-host "=================================="
docker desktop start
docker run --name example -e MYSQL_ALLOW_EMPTY_PASSWORD=yes -p 3306:3306 -d mysql:8.4
write-host "OK✅"

write-host "=================================="
write-host "Building the databases & tables....."
write-host "=================================="
python ./server.py
write-host "OK✅"


write-host "=================================="
write-host "Starting the server....."
write-host "=================================="
write-host "OK✅"

write-host "=================================="
write-host "Now to run me use UI Swagger in.."
write-host "http://127.0.0.1:8000/docs"
write-host "=================================="

uvicorn server:app --reload





