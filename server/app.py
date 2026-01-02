#!/usr/bin/env python3

from flask import Flask, make_response, jsonify, request, session
from flask_migrate import Migrate
from flask_restful import Api, Resource

from models import db, Article, User, ArticlesSchema, UserSchema

app = Flask(__name__)
app.secret_key = b'Y\xf1Xz\x00\xad|eQ\x80t \xca\x1a\x10K'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

migrate = Migrate(app, db)

db.init_app(app)

api = Api(app)

class ClearSession(Resource):

    def delete(self):
    
        session['page_views'] = None
        session['user_id'] = None

        return {}, 204

class IndexArticle(Resource):
    
    def get(self):
        articles = [ArticlesSchema().dump(article) for article in Article.query.all()]
        return articles, 200

class ShowArticle(Resource):

    def get(self, id):
        session['page_views'] = 0 if not session.get('page_views') else session.get('page_views')
        session['page_views'] += 1

        if session['page_views'] <= 3:

            article = Article.query.filter(Article.id == id).first()
            article_json = ArticlesSchema.dump(article)

            return make_response(article_json, 200)

        return {'message': 'Maximum pageview limit reached'}, 401

class Login(Resource):
    def post(self):
        # get username from the request JSON
        data = request.get_json()
        username = data.get('username')

        # find the user by username
        user = User.query.filter(User.username == username).first()

        # store the user's id 
        session['user_id'] = user.id

        # return the user as JSON with 200
        user_json = UserSchema().dump(user)
        return user_json, 200


class Logout(Resource):
    def delete(self):
        # remove the user_id from session
        session['user_id'] = None

        # return no content with 204
        return {}, 204


class CheckSession(Resource):
    def get(self):
        # get the current user_id from session
        user_id = session.get('user_id')

        # if user_id exists, return that user
        if user_id:
            user = User.query.filter(User.id == user_id).first()
            user_json = UserSchema().dump(user)
            return user_json, 200

        # if no user_id, not logged in
        return {}, 401

api.add_resource(Login, '/login')
api.add_resource(Logout, '/logout')
api.add_resource(CheckSession, '/check_session')


api.add_resource(ClearSession, '/clear')
api.add_resource(IndexArticle, '/articles')
api.add_resource(ShowArticle, '/articles/<int:id>')

if __name__ == '__main__':
    app.run(port=5555, debug=True)
