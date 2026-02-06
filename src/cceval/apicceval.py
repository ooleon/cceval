from fastapi import FastAPI

app = FastAPI()



@app.get('/hello')
def hello_world():
    # Return a JSON response
    return {'message': 'Hello, World!'}

@app.get('/')
def root():
    # Return a JSON response
    return "<h1>root</h1> <p>root</p>"

if __name__ == '__main__':
    # Run the application
    app.run(debug=True)
