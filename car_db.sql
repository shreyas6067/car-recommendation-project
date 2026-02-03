-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: May 20, 2025 at 12:36 PM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.0.28

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `car_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `id` int(11) NOT NULL,
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`id`, `username`, `password`) VALUES
(1, 'admin', 'admin');

-- --------------------------------------------------------

--
-- Table structure for table `cars`
--

CREATE TABLE `cars` (
  `Id` int(11) NOT NULL,
  `CarName` varchar(100) NOT NULL,
  `CarBrand` varchar(100) NOT NULL,
  `FuelType` varchar(50) DEFAULT NULL,
  `CarType` varchar(50) DEFAULT NULL,
  `DriveType` varchar(50) DEFAULT NULL,
  `CarPrice` int(11) DEFAULT NULL,
  `CarColor` varchar(255) NOT NULL,
  `Sunroof` tinyint(4) DEFAULT 0,
  `Camera360` tinyint(4) DEFAULT 0,
  `InfotainmentSystem` tinyint(4) DEFAULT 0,
  `PowerOutlets` tinyint(4) DEFAULT 0,
  `AutoHold` tinyint(4) DEFAULT 0,
  `VentilatedSeats` tinyint(4) DEFAULT 0,
  `ShowroomName` varchar(150) DEFAULT NULL,
  `ShowroomPhone` varchar(20) DEFAULT NULL,
  `ShowroomAddress` varchar(255) DEFAULT NULL,
  `FrontImage` varchar(255) DEFAULT NULL,
  `RearImage` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cars`
--

INSERT INTO `cars` (`Id`, `CarName`, `CarBrand`, `FuelType`, `CarType`, `DriveType`, `CarPrice`, `CarColor`, `Sunroof`, `Camera360`, `InfotainmentSystem`, `PowerOutlets`, `AutoHold`, `VentilatedSeats`, `ShowroomName`, `ShowroomPhone`, `ShowroomAddress`, `FrontImage`, `RearImage`) VALUES
(1, 'i20', 'Hyundai', 'Petrol', 'Hatchback', 'FWD', 1000000, '', 0, 0, 1, 1, 0, 1, 'mai hyundai', '1234567890', 'kolhapur', 'static/cars/Hyundai/i20-exterior-front-view.webp', 'static/cars/Hyundai/i20-exterior-rear-view.webp'),
(2, 'creta', 'Hyundai', 'Diesel', 'SUV', 'RWD', 1200000, '', 1, 1, 1, 1, 1, 1, 'mai hyundai', '1234567890', 'kolhapur', 'static/cars/Hyundai/creta-exterior-front-view.webp', 'static/cars/Hyundai/creta-exterior-rear-view.webp'),
(3, 'bolero', 'Mahindra', 'Diesel', 'Sedan', 'Auto', 1000000, '', 1, 0, 1, 1, 0, 0, 'mahindra', '4321678906', 'kolhapur', 'static/cars/Mahindra/bolerobolero-frontview.jpg', 'static/cars/Mahindra/bolerobolero-rearview.jpg'),
(4, 'Mercedes-Benz C-Class', 'Mercedes', 'Diesel', 'SUV', 'Manual', 5900000, '', 1, 1, 0, 1, 0, 0, 'Mercedes', '7894561235', 'Mumbai', 'static/cars/Mercedes/e-class-exterior-front-view.webp', 'static/cars/Mercedes/e-class-exterior-rear-view.webp'),
(5, 'Alto K10', 'Maruti Suzuki', 'Petrol', 'Hatchback', 'Manual', 420000, '', 0, 0, 1, 1, 0, 0, 'Maruti Arena', '9876543210', 'Mumbai, Maharashtra', 'static/cars/Maruti Suzuki/Altok10_frontimg.jpg', 'static/cars/Maruti Suzuki/Altok10_rearimg.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `feedback`
--

CREATE TABLE `feedback` (
  `id` int(11) NOT NULL,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `message` text DEFAULT NULL,
  `submitted_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `feedback`
--

INSERT INTO `feedback` (`id`, `name`, `email`, `message`, `submitted_at`) VALUES
(1, 'Jane Smith', 'janesmith@example.com', 'good', '2025-05-08 11:06:45');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `phone`, `email`, `address`, `city`) VALUES
(1, 'Jane Smith', '9876543210', 'janesmith@example.com', '456 Oak Avenue, Rivertown', 'Landon');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin`
--
ALTER TABLE `admin`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `cars`
--
ALTER TABLE `cars`
  ADD PRIMARY KEY (`Id`);

--
-- Indexes for table `feedback`
--
ALTER TABLE `feedback`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin`
--
ALTER TABLE `admin`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `cars`
--
ALTER TABLE `cars`
  MODIFY `Id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `feedback`
--
ALTER TABLE `feedback`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
