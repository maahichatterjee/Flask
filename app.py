#building CRUD API application

#step1  (initialize flask and create in memory)
from flask import Flask, jsonify, request
app = Flask(__name__)

items_db = [{"id": 1, "name": "mahima"}, 
            {"id": 2, "name": "cutie"}]

#step2 (read all items)
@app.route('/items', methods=['GET'])
def return_all_items():
    return jsonify(items_db)


#step 3 (get a single item)
@app.route('/items/<int:int_id>', methods=['GET'])
def get_single_item(int_id):
    for item in items_db:
        if item["id"]== int_id:
            return jsonify(item)
    return ({"message":"item does not exist"})

    
#step4: create a new item
@app.route('/items' , methods=['POST'])
def create_item():
    data = request.get_json()

    new_item ={ "id":len(items_db)+1,
               "name": data.get("name")
               }
    items_db.append(new_item)
    return jsonify (new_item)



#step5: update an existing item 
@app.route('/items/<int:item_id>',methods=['PUT'])
def update_single_item(item_id):
    data = request.get_json()
    for item in items_db:
        if item['id']== item_id:
            item["name"]= data.get("name", item["name"])
            return jsonify(item)
    return({"message":"items does not exist"})
    


#delete an item 
@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    for item in items_db:
        if item["id"]==item_id:
            items_db.remove(item)
            return jsonify({"message":"item deleted"})
    return jsonify ({'error':'item not found'})


if __name__=="__main__":
    app.run(port=3000)






