#building CRUD API application

#step1  (initialize flask and create in memory)
from flask import Flask, jsonify
app = Flask(__name__)

items_db = [{"id":1, "name":"shivansh"},
            {"id":2, "name":"mahima"}]

#step 3 (get a single item)
@app.route('/items,<int:item_id>',methods=['GET'])
def get_single_item(item_id):
    for item in items_db:
        if item["id"]== item_id:
            return jsonify(item)
    return jsonify({"message":"item not found"})


#step4: create a new item
@app.route('/items,<int:item_id>',methods=['GET'])


#step5: update an existing item 

    

#delete an item 
if __name__=='__main__':
    app.run(port=3000)
    










