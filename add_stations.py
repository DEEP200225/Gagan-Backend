from app.database import SessionLocal
from app.models import Station

stations = [
{
"id":1,
"code":"211",
"name":"Madurai",
"latitude":9.837211455,
"longitude":78.09125937,
"height":146.4715448,
"ip_address":"172.27.80.13"
},

{
"id":2,
"code":"212",
"name":"Delhi",
"latitude":28.66585634,
"longitude":77.0448323,
"height":215.9516439,
"ip_address":"N/A"
},

{
"id":3,
"code":"213",
"name":"Bangalore",
"latitude":12.96852463,
"longitude":77.71472955,
"height":916.4822151,
"ip_address":"172.27.175.59"
},

{
"id":4,
"code":"214",
"name":"Ahmedabad",
"latitude":23.06433916,
"longitude":72.61916781,
"height":62.10953125,
"ip_address":"172.29.36.124"
},

{
"id":5,
"code":"301",
"name":"Hyderabad",
"latitude":17.44959167,
"longitude":78.47023658,
"height":550.3533682,
"ip_address":"172.22.113.218"
},

{
"id":6,
"code":"302",
"name":"Bhopal",
"latitude":23.28529086,
"longitude":77.34167588,
"height":536.5020162,
"ip_address":"172.29.56.51"
},

{
"id":7,
"code":"304",
"name":"Lucknow",
"latitude":26.76448903,
"longitude":80.8887442,
"height":133.3329661,
"ip_address":"172.21.47.163"
},

{
"id":8,
"code":"305",
"name":"Shimla",
"latitude":31.08548792,
"longitude":77.06629498,
"height":1556.778067,
"ip_address":"172.21.72.175"
},

{
"id":9,
"code":"306",
"name":"Agatti",
"latitude":10.82815327,
"longitude":72.1793425,
"height":12.62358682,
"ip_address":"172.26.27.5"
},

{
"id":10,
"code":"308",
"name":"Port Blair",
"latitude":11.65037508,
"longitude":92.73252426,
"height":19.90240171,
"ip_address":"172.30.5.86"
},

{
"id":11,
"code":"309",
"name":"Mumbai",
"latitude":19.08912557,
"longitude":72.84469599,
"height":6.471236799,
"ip_address":"172.29.4.205"
},

{
"id":12,
"code":"310",
"name":"Bagdogra",
"latitude":26.68458024,
"longitude":88.32540927,
"height":128.8213191,
"ip_address":"172.25.56.63"
},

{
"id":13,
"code":"311",
"name":"Aizwal",
"latitude":23.83999274,
"longitude":92.62362918,
"height":453.2057,
"ip_address":"172.25.1.54"
},

{
"id":14,
"code":"312",
"name":"Guwahati",
"latitude":26.12778223,
"longitude":91.59421385,
"height":48.88945437,
"ip_address":"172.25.7.57"
},

{
"id":15,
"code":"313",
"name":"Kolkata",
"latitude":22.678633,
"longitude":88.450966,
"height":9.581215,
"ip_address":"172.23.3.254"
},

{
"id":16,
"code":"315",
"name":"Raipur",
"latitude":21.18097148,
"longitude":81.74920968,
"height":343.1540656,
"ip_address":"172.29.98.79"
},

{
"id":17,
"code":"316",
"name":"Vizag",
"latitude":17.72780974,
"longitude":83.22600818,
"height":20.93756358,
"ip_address":"172.23.56.109"
},

{
"id":18,
"code":"357",
"name":"Gaya",
"latitude":24.74030186,
"longitude":84.95717523,
"height":110.0406961,
"ip_address":"172.23.64.200"
},

{
"id":19,
"code":"363",
"name":"Trivandrum",
"latitude":8.47663752,
"longitude":76.91970297,
"height":34.36406087,
"ip_address":"172.27.94.248"
},

{
"id":20,
"code":"526",
"name":"Hubli",
"latitude":15.3567403,
"longitude":75.07944751,
"height":691.4521884,
"ip_address":"172.26.32.205"
},

{
"id":21,
"code":"705",
"name":"Nagpur",
"latitude":21.09006308,
"longitude":79.05934897,
"height":318.2792893,
"ip_address":"172.29.48.53"
},

{
"id":22,
"code":"710",
"name":"Aurangabad",
"latitude":19.86086169,
"longitude":75.39869525,
"height":584.7393192,
"ip_address":"172.29.88.190"
},

{
"id":23,
"code":"914",
"name":"Bhubaneswar",
"latitude":20.25941628,
"longitude":85.81454896,
"height":47.7930173,
"ip_address":"172.23.40.34"
},

{
"id":24,
"code":"915",
"name":"Khajuraho",
"latitude":24.81569904,
"longitude":79.91416286,
"height":224.5363802,
"ip_address":"172.26.21.145"
},

{
"id":25,
"code":"916",
"name":"Jodhpur",
"latitude":26.26371589,
"longitude":73.05055151,
"height":232.6639633,
"ip_address":"172.21.120.214"
}

]

db = SessionLocal()

for s in stations:

    existing = db.query(Station).filter(Station.id == s["id"]).first()

    if not existing:

        station = Station(
            id=s["id"],
            code=s["code"],
            name=s["name"],
            latitude=s["latitude"],
            longitude=s["longitude"],
            height=s["height"],
            ip_address=s["ip_address"]
        )

        db.add(station)

db.commit()
db.close()

print("All stations inserted successfully")