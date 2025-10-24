import express from 'express'
import cors from 'cors'
import 'dotenv/config'
// import { connect } from 'mongoose';
import { connectDB } from './config/db.js';
import userRoutes from './routes/userRoutes.js';
// import userRoutes from './routes/userRoutes.js';

const app = express();
const port = 4000;

app.use(cors())

// connect db 
connectDB();

// middlewares
app.use(express.json())

app.use('/api/auth', userRoutes)

// routes
app.get('/', (req, res) =>{
    res.send('api working')
})

app.listen(port, () => {
    console.log(`server started on http://localhost:${port}`);
})