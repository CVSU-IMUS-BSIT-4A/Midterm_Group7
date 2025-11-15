ITEC111 Lab Exam- Lost & Found API

POST /items
Add a found item.
- Body: name, location_found, date_found (YYYY-MM-DD)
- Returns item with: id, claimed=False, owner_phone=None
- Status: 201 Created

GET /items
Browse/search items.
- Query: q, claimed, skip, limit
- Status: 200 OK

GET /items/{id}
Get one item.
- Status: 200 OK or 404

PUT /items/{id}
Replace the whole record, including claim info.
- Body: all fields except id
- Status: 200 OK or 404

DELETE /items/{id}
Delete an item.
- Status: 204 No Content or 404

-Run


GROUP 7:
Darryl Jedidiah Aranzasu
Darrylene Kaela Aranzasu
Demrose Carla Gangan
Darryl Jedidiah Aranzasu
Darrylene Kaela Aranzasu
Demrose Carla Gangan
