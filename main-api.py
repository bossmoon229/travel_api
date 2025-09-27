
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy #ORM

app = Flask(__name__)

#create db

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///travel.db"

db = SQLAlchemy(app)

class Destination(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    destination = db.Column(db.String(50), nullable= False)
    country = db.Column(db.String(50), nullable= False)
    rating = db.Column(db.Float(50), nullable= False)



    def to_dict(self):
        return{
            "id":self.id,
            "destination" : self.destination,
            "country": self.country,
            "rating": self.rating
        }

with app.app_context():
    db.create_all()

# https://www.travel.io/
#create routes
@app.route("/")
def home():
    return jsonify({"message" : "Welcome to the travel API"})

# https://www.travel.io/destinations
@app.route("/destinations" , methods=["GET"])
def get_destinations():
    destinations = Destination.query.all()

    country = request.args.get("country", type=str)
    rating = request.args.get("rating", type=float)
    sort= request.args.get("rating", type=float)
    order= request.args.get("order", type=float)

    query = Destination.query

    if country:
        query = query.filter_by(country = country)
    if rating:
        query = query.filter_by(rating = rating)

    if sort == "rating":
        query = query.order_by(Destination.rating.desc())
    else:
        query = query.order_by(Destination.rating.asc())

    destinations = query.all()

    if destinations:

        return jsonify([destination.to_dict() for destination in destinations])
    else:
        return jsonify({"message": "wrong in sorting"}), 400




#find a country
@app.route("/destinations/<string:country>", methods=["GET"])
def get_country(country):
    destinations = Destination.query.filter_by(country=country).all()
    if destinations:
        return jsonify([destination.to_dict() for destination in destinations])
    else:
        return jsonify({"message": "wrong everything"}), 400

#find rating
@app.route("/destinations/rating/<float:rating>", methods=["GET"])
def get_rating(rating):
    destinations = Destination.query.filter_by(rating=rating).all()
    if destinations:
        return jsonify([destination.to_dict() for destination in destinations])

    else:
        return jsonify({"message": "Can't find something. Or its wrong"}), 400


#sort by request



# https://www.travel.io/destinations/2
@app.route("/destinations/<int:destination_id>", methods=["GET"])
def get_destination(destination_id):
    destination = Destination.query.get(destination_id)
    if destination:
        return jsonify(destination.to_dict())
    else:
        return jsonify({"error": "Destination not found"}), 404



#POST request
@app.route("/destinations", methods=["POST"])
def add_destination():
    data = request.get_json()

    if not isinstance(data["destination"], str) or not isinstance(data["country"], str):
        return jsonify({"message": "destination and country must be strings"}), 400

    if not isinstance(data["rating"], (int, float)):  # дозволяє і int, і float
        return jsonify({"message": "rating must be a number"}), 400

    new_destination = Destination(destination=data["destination"],
                                  country=data["country"],
                                  rating=data["rating"])
    db.session.add(new_destination)
    db.session.commit()

    return jsonify(new_destination.to_dict()), 201





#PUT -> update
@app.route("/destinations/<int:destination_id>", methods=["PUT"])
def update_destination(destination_id):
    data = request.get_json()

    destination = Destination.query.get(destination_id)
    if destination:
        destination.destination = data.get("destination", destination.destination)
        destination.country = data.get("country", destination.country)
        destination.rating = data.get("rating", destination.rating)

        db.session.commit()

        return jsonify(destination.to_dict())
    else:
        return jsonify({"error": "Destination not found"}), 404


#DELETE
@app.route("/destinations/<int:destination_id>", methods=["DELETE"])
def delete_destination(destination_id):
    destination = Destination.query.get(destination_id)
    if destination:
        db.session.delete(destination)
        db.session.commit()

        return jsonify({"message": "destination was deleted"})
    else:
        return jsonify({"error": "Destination not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)