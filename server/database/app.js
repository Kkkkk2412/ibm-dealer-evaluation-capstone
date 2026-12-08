
const express = require('express');
const mongoose = require('mongoose');
const fs = require('fs');
const path = require('path');
const cors = require('cors');

const app = express();
const port = process.env.PORT || 3030;

app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: false }));

// Read JSON data from the data folder
const reviews_data = JSON.parse(
    fs.readFileSync(path.join(__dirname, 'data', 'reviews.json'), 'utf8')
);

const dealerships_data = JSON.parse(
    fs.readFileSync(path.join(__dirname, 'data', 'dealerships.json'), 'utf8')
);

const cars_data = JSON.parse(
    fs.readFileSync(path.join(__dirname, 'data', 'car_records.json'), 'utf8')
);

// MongoDB models
const Reviews = require('./review');
const Dealerships = require('./dealership');
const Cars = require('./inventory');

// Home route
app.get('/', (req, res) => {
    res.send('Welcome to the Mongoose API');
});

// Get all reviews
app.get('/fetchReviews', async (req, res) => {
    try {
        const documents = await Reviews.find();
        res.json(documents);
    } catch (error) {
        res.status(500).json({ error: 'Error fetching reviews' });
    }
});

// Get reviews by dealer ID
app.get('/fetchReviews/dealer/:id', async (req, res) => {
    try {
        const documents = await Reviews.find({
            dealership: Number(req.params.id)
        });
        res.json(documents);
    } catch (error) {
        res.status(500).json({ error: 'Error fetching dealer reviews' });
    }
});

// Get all dealerships
app.get('/fetchDealers', async (req, res) => {
    try {
        const documents = await Dealerships.find();
        res.json(documents);
    } catch (error) {
        res.status(500).json({ error: 'Error fetching dealerships' });
    }
});

// Get dealerships by state
app.get('/fetchDealers/:state', async (req, res) => {
    try {
        const documents = await Dealerships.find({
            state: { $regex: `^${req.params.state}$`, $options: 'i' }
        });
        res.json(documents);
    } catch (error) {
        res.status(500).json({ error: 'Error fetching dealerships by state' });
    }
});

// Get dealer by ID
app.get('/fetchDealer/:id', async (req, res) => {
    try {
        const documents = await Dealerships.findOne({
            id: Number(req.params.id)
        });

        if (!documents) {
            return res.status(404).json({ error: 'Dealer not found' });
        }

        res.json(documents);
    } catch (error) {
        res.status(500).json({ error: 'Error fetching dealer' });
    }
});

// Get all cars
app.get('/fetchCars', async (req, res) => {
    try {
        const documents = await Cars.find();
        res.json(documents);
    } catch (error) {
        res.status(500).json({ error: 'Error fetching cars' });
    }
});

// Insert a review
app.post('/insert_review', async (req, res) => {
    try {
        const data = req.body;

        if (
            !data.name ||
            !data.dealership ||
            !data.review ||
            !data.purchase_date ||
            !data.car_make ||
            !data.car_model ||
            !data.car_year
        ) {
            return res.status(400).json({
                error: 'Missing required review information'
            });
        }

        const lastReview = await Reviews.findOne().sort({ id: -1 });
        const new_id = lastReview ? lastReview.id + 1 : 1;

        const review = new Reviews({
            id: new_id,
            name: data.name,
            dealership: Number(data.dealership),
            review: data.review,
            purchase: data.purchase,
            purchase_date: data.purchase_date,
            car_make: data.car_make,
            car_model: data.car_model,
            car_year: Number(data.car_year)
        });

        const savedReview = await review.save();
        res.status(201).json(savedReview);

    } catch (error) {
        console.error(error);
        res.status(500).json({ error: 'Error inserting review' });
    }
});

// Initialize database without deleting existing records
async function startServer() {
    try {
        await mongoose.connect(
            process.env.MONGODB_URI ||
            'mongodb://127.0.0.1:27017/dealershipsDB'
        );

        console.log('Connected to MongoDB');

        if (await Reviews.countDocuments() === 0) {
            await Reviews.insertMany(reviews_data.reviews);
            console.log('Reviews data imported');
        }

        if (await Dealerships.countDocuments() === 0) {
            await Dealerships.insertMany(dealerships_data.dealerships);
            console.log('Dealerships data imported');
        }

        if (await Cars.countDocuments() === 0) {
            await Cars.insertMany(cars_data.cars);
            console.log('Cars data imported');
        }

        app.listen(port, () => {
            console.log(`Server is running on http://localhost:${port}`);
        });

    } catch (error) {
        console.error('Server startup failed:', error);
        process.exit(1);
    }
}

startServer();
