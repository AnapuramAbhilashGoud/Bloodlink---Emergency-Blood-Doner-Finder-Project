import { initializeApp } from "https://www.gstatic.com/firebasejs/12.0.0/firebase-app.js";
import { getAuth } from "https://www.gstatic.com/firebasejs/12.0.0/firebase-auth.js";
import { getFirestore } from "https://www.gstatic.com/firebasejs/12.0.0/firebase-firestore.js";

const firebaseConfig = {
    apiKey: "AIzaSyDr5UFYo3hcIPSE7IvM78Q4unu_1EImW4Y",
    authDomain: "bloodlink-36f9d.firebaseapp.com",
    projectId: "bloodlink-36f9d",
    storageBucket: "bloodlink-36f9d.firebasestorage.app",
    messagingSenderId: "1058724658206",
    appId: "1:1058724658206:web:34ca896f8e4d1dc7a1420f"
};

const app = initializeApp(firebaseConfig);

export const auth = getAuth(app);
export const db = getFirestore(app);