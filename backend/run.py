from app import create_app

# Initialize the app using the factory function
app = create_app()

if __name__ == "__main__":
    # host='0.0.0.0' allows external devices (like your phone) to connect
    app.run(host='0.0.0.0', port=5000, debug=True)