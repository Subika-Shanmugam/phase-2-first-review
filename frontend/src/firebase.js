import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";

const firebaseConfig = {
  apiKey: "AIzaSyApL38W3VXr8RjGaXqR_XqxyqoYQinnawU",
  authDomain: "speedpt-health-platform.firebaseapp.com",
  projectId: "speedpt-health-platform",
  storageBucket: "speedpt-health-platform.firebasestorage.app",
  messagingSenderId: "613341511747",
  appId: "1:613341511747:web:5b1972ce58ae834f3754f6"
};

const app = initializeApp(firebaseConfig);
export const db = getFirestore(app);
