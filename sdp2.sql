-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Mar 24, 2025 at 04:35 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `sdp2`
--

-- --------------------------------------------------------

--
-- Table structure for table `tbl_admin`
--

CREATE TABLE `tbl_admin` (
  `admin_id` int(11) NOT NULL,
  `admin_name` text NOT NULL,
  `admin_email` varchar(50) NOT NULL,
  `admin_password` varchar(20) NOT NULL,
  `admin_contactno` bigint(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_admin`
--

INSERT INTO `tbl_admin` (`admin_id`, `admin_name`, `admin_email`, `admin_password`, `admin_contactno`) VALUES
(1, 'khushi', 'khushipatel08679@gmail.com', '12', 8128877454);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_area`
--

CREATE TABLE `tbl_area` (
  `area_id` int(11) NOT NULL,
  `area_name` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_area`
--

INSERT INTO `tbl_area` (`area_id`, `area_name`) VALUES
(1, 'Nikol'),
(2, 'Naroda'),
(3, 'Thakkar-Nager'),
(4, 'Bapu-Nager'),
(5, 'India-Colony');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_cart`
--

CREATE TABLE `tbl_cart` (
  `cart_id` int(11) NOT NULL,
  `qty` int(11) NOT NULL,
  `cust_id` int(11) NOT NULL,
  `product_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_cart`
--

INSERT INTO `tbl_cart` (`cart_id`, `qty`, `cust_id`, `product_id`) VALUES
(2, 4, 2, 7),
(3, 1, 5, 14),
(4, 3, 3, 60),
(5, 1, 4, 11),
(17, 5, 1, 3);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_categories`
--

CREATE TABLE `tbl_categories` (
  `category_id` int(11) NOT NULL,
  `category_name` varchar(25) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_categories`
--

INSERT INTO `tbl_categories` (`category_id`, `category_name`) VALUES
(1, 'Appetizer'),
(2, 'Main-Course'),
(3, 'Desserts'),
(4, 'Beverages'),
(5, 'Side dishes');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_customer`
--

CREATE TABLE `tbl_customer` (
  `cust_id` int(11) NOT NULL,
  `cust_name` varchar(20) NOT NULL,
  `cust_email` varchar(30) NOT NULL,
  `cust_password` varchar(10) NOT NULL,
  `phone_no` bigint(10) NOT NULL,
  `cust_address` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_customer`
--

INSERT INTO `tbl_customer` (`cust_id`, `cust_name`, `cust_email`, `cust_password`, `phone_no`, `cust_address`) VALUES
(1, 'Khushi Patel', 'patelkhushi0525@gmail.com', '12', 9825789454, 'd-51 Mahavir Banglows,nikol,Ahmedabad-382350.'),
(2, 'Jinal Pansuriya', 'jinalpatel55@gmail.com', '321', 7383930222, 'H-51 Nalanda Aaryan,nikol,Ahmedabad-382350.'),
(3, 'Denisha Desai', 'denisha98@gmail.com', '123', 8128877455, '81/3 Matru society,nikol,Ahmedabad-382350.'),
(4, 'Apexa Kapdi', 'kapdiapexa12@gmail.com', '999', 8238627792, 'A-201 shivalay recidency,Nava-naroda,Ahmedabad-382350.'),
(5, 'Tisha Patel', 'tishapatel525@gmail.com', '1234', 973703583, 'g-501 swaminarayan Banglows,bapunager,Ahmedabad-382350.'),
(6, 'Megha Panchal', 'megha672@gmail.com', '12345', 9737099847, 'D-103 Shiv Residency, Nikol Road, Ahmedabad, Near Gangotri Circle Ahmedabad Gujarat India, 382350');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_custpackage`
--

CREATE TABLE `tbl_custpackage` (
  `custpack_id` int(11) NOT NULL,
  `custpack_date` varchar(15) NOT NULL,
  `custpack_time` time NOT NULL,
  `no_of_person` int(3) NOT NULL,
  `custpack_status` varchar(20) NOT NULL,
  `total_price` int(3) NOT NULL,
  `cust_id` int(11) NOT NULL,
  `menu_id` int(11) NOT NULL,
  `packageid` int(11) NOT NULL,
  `details` varchar(500) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_custpackage`
--

INSERT INTO `tbl_custpackage` (`custpack_id`, `custpack_date`, `custpack_time`, `no_of_person`, `custpack_status`, `total_price`, `cust_id`, `menu_id`, `packageid`, `details`) VALUES
(1, '2025-01-15', '15:30:00', 100, 'Confirm', 30000, 1, 1, 0, ''),
(2, '2025-01-23', '17:21:00', 90, 'Confirm', 27000, 2, 2, 0, ''),
(3, '2025-01-13', '16:22:00', 130, 'Pending', 35000, 3, 3, 0, ''),
(5, '2025-01-16', '17:17:00', 150, 'Confirm', 37000, 5, 5, 0, ''),
(6, '', '00:00:00', 0, 'Pending', 0, 1, 0, 0, ''),
(7, '2025-03-25', '10:00:00', 20, 'Pending', 0, 1, 0, 0, 'aaa');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_delivery`
--

CREATE TABLE `tbl_delivery` (
  `delivery_id` int(11) NOT NULL,
  `delivery_date` varchar(15) NOT NULL,
  `delivery_time` time NOT NULL,
  `delivery_status` varchar(20) NOT NULL,
  `delivery_address` text NOT NULL,
  `order_id` int(11) NOT NULL,
  `area_id` int(11) NOT NULL,
  `delivery_name` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_delivery`
--

INSERT INTO `tbl_delivery` (`delivery_id`, `delivery_date`, `delivery_time`, `delivery_status`, `delivery_address`, `order_id`, `area_id`, `delivery_name`) VALUES
(1, '21-02-2025', '10:14:00', 'Pending', 'd-51 Mahavir Banglows,nikol,Ahmedabad-382350.', 1, 1, 'Bhavya Patel'),
(2, '13-02-2025', '11:30:00', 'Pending', 'H-51 Nalanda Aaryan,nikol,Ahmedabad-382350.', 2, 1, 'Manish Bhuva'),
(3, '17-02-2025', '10:15:00', 'Ready', '81/3 Matru society,nikol,Ahmedabad-382350.', 3, 1, 'Manish Bhuva'),
(4, '18-02-2025', '09:30:00', 'Pending', 'A-201 shivalay recidency,nava naroda,Ahmedabad-382350.', 2, 1, 'Bhavy Patel'),
(5, '19-02-2025', '10:35:00', 'Ready', 'g-50,Swaminarayan banglows,Bapunager,Ahmedabad-382350.', 5, 4, 'Manish Bhuva'),
(6, '23-02-2025', '00:00:00', 'Pending', 'D-103 Shiv Residency, Nikol Road, Ahmedabad, Near Gangotri Circle Ahmedabad Gujarat India, 382350', 6, 0, 'Megha Panchal'),
(7, '24-02-2025', '00:00:00', 'Pending', 'c-402 shivalay recidency', 7, 0, 'tisha devani'),
(8, '25-02-2025', '00:00:00', 'Pending', 'sz', 8, 0, 'kkk'),
(9, '26-02-2025', '00:00:00', 'Pending', 'D-103 Shiv Residency, Nikol Road, Ahmedabad, Near Gangotri Circle Ahmedabad Gujarat India, 382350', 9, 0, 'ronak patel'),
(10, '03-03-2025', '00:00:00', 'Pending', 'c-402 shivalay recidency', 10, 0, 'abc');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_event`
--

CREATE TABLE `tbl_event` (
  `event_id` int(11) NOT NULL,
  `event_name` varchar(20) NOT NULL,
  `event_time` time NOT NULL,
  `event_date` varchar(15) NOT NULL,
  `packge_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_event`
--

INSERT INTO `tbl_event` (`event_id`, `event_name`, `event_time`, `event_date`, `packge_id`) VALUES
(1, 'Birthday-Party', '16:30:00', '2024-12-23', 1),
(2, 'Corporate-Event', '17:30:00', '2025-01-05', 2),
(3, 'Farewell-Party', '18:30:00', '2024-12-31', 3),
(4, 'Anniversary-Party', '10:00:00', '2024-05-10', 2);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_feedback`
--

CREATE TABLE `tbl_feedback` (
  `feedback_id` int(11) NOT NULL,
  `rating` int(5) NOT NULL,
  `cust_id` int(11) NOT NULL,
  `details` varchar(200) NOT NULL,
  `fdate` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_feedback`
--

INSERT INTO `tbl_feedback` (`feedback_id`, `rating`, `cust_id`, `details`, `fdate`) VALUES
(1, 4, 1, 'Very Good', '21-02-2025'),
(2, 4, 2, 'Very Good', '13-02-2025'),
(3, 5, 3, 'Good', '17-02-2025'),
(4, 5, 4, 'Very Good', '18-02-2025'),
(5, 3, 5, 'Good', '19-02-2025'),
(6, 0, 6, 'Excellent Food', '23-02-2025'),
(7, 0, 1, 'good', '26-02-2025'),
(8, 0, 1, '', '03-03-2025'),
(9, 0, 1, '', '03-03-2025');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_hall`
--

CREATE TABLE `tbl_hall` (
  `hall_id` int(11) NOT NULL,
  `capacity` int(3) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_hall`
--

INSERT INTO `tbl_hall` (`hall_id`, `capacity`) VALUES
(1, 300),
(2, 350),
(3, 320),
(4, 250),
(5, 300);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_hallbooking`
--

CREATE TABLE `tbl_hallbooking` (
  `hbooking_id` int(11) NOT NULL,
  `hbooking_date` varchar(15) NOT NULL,
  `hbooking_time` time NOT NULL,
  `num_of_guest` int(3) NOT NULL,
  `hbooking_status` varchar(20) NOT NULL,
  `cust_id` int(11) NOT NULL,
  `hall_id` int(11) NOT NULL,
  `event_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_hallbooking`
--

INSERT INTO `tbl_hallbooking` (`hbooking_id`, `hbooking_date`, `hbooking_time`, `num_of_guest`, `hbooking_status`, `cust_id`, `hall_id`, `event_id`) VALUES
(1, '2024-12-23', '20:00:00', 300, 'cancel', 1, 1, 1),
(2, '2025-01-05', '19:30:00', 350, 'Confirmed', 2, 2, 3),
(3, '2024-12-31', '22:00:00', 320, 'Pending', 3, 3, 2),
(4, '2024-06-25', '16:00:00', 250, 'Pending', 4, 4, 4),
(5, '2025-02-28', '19:20:00', 300, 'Pending', 5, 1, 4),
(8, '2025-02-26', '22:20:00', 300, 'Pending', 6, 0, 1),
(9, '2025-03-26', '10:00:00', 11, 'Pending', 1, 0, 1);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_invoice`
--

CREATE TABLE `tbl_invoice` (
  `invoice_id` int(11) NOT NULL,
  `invoice_date` varchar(15) NOT NULL,
  `invoice_time` time NOT NULL,
  `invoice_amount` int(3) NOT NULL,
  `cust_id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_invoice`
--

INSERT INTO `tbl_invoice` (`invoice_id`, `invoice_date`, `invoice_time`, `invoice_amount`, `cust_id`, `order_id`) VALUES
(1, '21-02-2025', '20:14:00', 300, 1, 1),
(2, '13-02-2025', '12:30:00', 330, 2, 2),
(3, '17-02-2025', '13:15:00', 450, 3, 3),
(4, '18-02-2025', '19:30:00', 380, 4, 4),
(6, '2025-03-03', '21:15:00', 200, 1, 9),
(7, '2025-03-04', '12:46:00', 100, 3, 2);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_menu`
--

CREATE TABLE `tbl_menu` (
  `menu_id` int(11) NOT NULL,
  `menu_name` varchar(25) NOT NULL,
  `Description` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_menu`
--

INSERT INTO `tbl_menu` (`menu_id`, `menu_name`, `Description`) VALUES
(1, 'Breakfast Menu', 'Morning meals & drinks'),
(2, 'Lunch Menu', 'Midday Vegetrain delights'),
(3, 'Dinner Menu', 'Hearty Vegetrain meals.'),
(4, 'Drinks Menu', 'Fresh juices , smoothies & tea'),
(5, 'Desserts menu', 'Sweet vegetrain treats');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_order`
--

CREATE TABLE `tbl_order` (
  `order_id` int(11) NOT NULL,
  `order_date` varchar(15) NOT NULL,
  `order_time` time NOT NULL,
  `total_amount` decimal(10,2) NOT NULL,
  `payment_method` varchar(10) NOT NULL,
  `order_status` varchar(20) NOT NULL,
  `cust_id` int(11) NOT NULL,
  `staff_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_order`
--

INSERT INTO `tbl_order` (`order_id`, `order_date`, `order_time`, `total_amount`, `payment_method`, `order_status`, `cust_id`, `staff_id`) VALUES
(2, '13-02-2025', '11:30:00', 330.00, 'Online', 'pending', 2, 6),
(3, '18-02-2025', '10:15:00', 450.00, 'COD', 'Ready', 5, 6),
(4, '17-02-2025', '09:30:00', 380.00, 'Online', 'pending', 4, 4),
(5, '19-02-2025', '10:35:00', 200.00, 'COD', 'Ready', 3, 6),
(6, '23-02-2025', '00:00:00', 0.00, 'COD', 'Pending', 6, 0),
(8, '25-02-2025', '00:00:00', 0.00, 'COD', 'cancel', 1, 0),
(9, '26-02-2025', '00:00:00', 0.00, 'COD', 'cancel', 1, 0),
(10, '03-03-2025', '00:00:00', 0.00, 'COD', 'Pending', 1, 0);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_order_item`
--

CREATE TABLE `tbl_order_item` (
  `orderitem_id` int(11) NOT NULL,
  `quantity` int(3) NOT NULL,
  `price` int(3) NOT NULL,
  `order_id` int(11) NOT NULL,
  `product_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_order_item`
--

INSERT INTO `tbl_order_item` (`orderitem_id`, `quantity`, `price`, `order_id`, `product_id`) VALUES
(1, 1, 55, 1, 38),
(2, 1, 209, 1, 55),
(3, 2, 50, 2, 3),
(4, 3, 119, 3, 7),
(5, 1, 50, 4, 3),
(6, 1, 89, 6, 6),
(7, 1, 249, 6, 58),
(8, 2, 99, 7, 8),
(9, 2, 179, 7, 43),
(10, 3, 119, 8, 12),
(11, 1, 139, 8, 31),
(12, 1, 199, 8, 51),
(13, 1, 249, 8, 60),
(14, 1, 89, 8, 65),
(15, 1, 139, 9, 50),
(16, 4, 50, 10, 3),
(17, 3, 119, 10, 7);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_packge`
--

CREATE TABLE `tbl_packge` (
  `package_id` int(11) NOT NULL,
  `packge_name` varchar(20) NOT NULL,
  `discription` text NOT NULL,
  `packge_price` int(3) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_packge`
--

INSERT INTO `tbl_packge` (`package_id`, `packge_name`, `discription`, `packge_price`) VALUES
(1, 'Family-Combo', 'Two sabji,Naan(chapati),salad,dal-fry,rice,Butter-Milk,papad.', 350),
(2, 'Veg. Feast', 'Welcome Drink,Rice Items,Starters,Paneer sabji,Mix subji,Roti,salad,papad.', 250),
(3, 'Kids meal', 'Mini Sendwiches,Fruit Kabobs,Veggie Tacos,Apple Nachos.', 230);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_payment`
--

CREATE TABLE `tbl_payment` (
  `payment_id` int(11) NOT NULL,
  `payment_method` varchar(20) NOT NULL,
  `payment_status` varchar(20) NOT NULL,
  `payment_amount` int(11) NOT NULL,
  `order_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_payment`
--

INSERT INTO `tbl_payment` (`payment_id`, `payment_method`, `payment_status`, `payment_amount`, `order_id`) VALUES
(1, 'COD', 'pending', 300, 1),
(2, 'Online', 'pending', 330, 2),
(3, 'COD', 'Ready', 450, 3),
(4, 'Online', 'pending', 380, 5),
(5, 'COD', 'Ready', 200, 5);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_product`
--

CREATE TABLE `tbl_product` (
  `product_id` int(11) NOT NULL,
  `product_name` varchar(25) NOT NULL,
  `Description` text NOT NULL,
  `product_price` int(3) NOT NULL,
  `image_path` varchar(35) NOT NULL,
  `subcategory_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_product`
--

INSERT INTO `tbl_product` (`product_id`, `product_name`, `Description`, `product_price`, `image_path`, `subcategory_id`) VALUES
(1, 'Plain Tea', 'A refreshing and soothing cup of freshly brewed tea made from high-quality tea leaves.', 35, 'plain tea.jpg', 6),
(2, 'Masala Tea', 'A flavorful and aromatic blend of tea infused with a mix of traditional Indian spices, including cardamom, ginger, cloves, and cinnamon.', 40, 'masala chai.jpg', 6),
(3, 'Hot Coffee', 'Freshly brewed coffee made from premium beans, offering a rich aroma and bold flavor.', 50, 'hot coffee.jpg', 7),
(4, 'Black Coffee', 'Strong and pure black coffee with a robust and invigorating taste.', 65, 'black coffee.jpg', 7),
(5, 'Cold Coffee', 'A creamy and refreshing coffee blend, served chilled with a smooth texture.', 89, 'cold-coffee.jpg', 7),
(6, 'Cold coco', ' Made with a perfect blend of cocoa powder, milk, sugar, and ice, it offers a refreshing and velvety texture.', 89, 'cold coco.jpg', 9),
(7, 'Cold Chocolate Vanila', 'Made with a blend of fresh milk, cocoa, vanilla essence, and ice, this drink is a perfect balance of chocolaty richness and vanilla sweetness.', 119, 'cold chocolate vanila.jpg', 9),
(8, 'Orange juice', 'Fresh Orange Juice is a refreshing and naturally sweet beverage made from handpicked, juicy oranges. Rich in Vitamin C and antioxidants, this juice is a perfect thirst quencher, offering a tangy yet mildly sweet flavor.', 99, 'orange juice.jpg', 5),
(9, 'Pineapple juice', 'Fresh Pineapple Juice is a tropical and refreshing beverage made from ripe pineapples. Bursting with sweet and tangy flavors, this juice is rich in Vitamin C, antioxidants, and digestive enzymes.', 99, 'pineapple juice.jpg', 5),
(10, 'Guava juice', 'Fresh Guava Juice is a naturally sweet and mildly tangy beverage made from ripe guavas.', 89, 'guava juice.jpg', 5),
(11, 'Vanila Shake', 'Vanilla Shake is a rich, creamy, and delicious beverage made with smooth vanilla ice cream, fresh milk, and a touch of sugar.', 119, 'vanila shake.jpg', 9),
(12, 'Strawberry shake', 'Strawberry Shake is a deliciously smooth and creamy beverage made with fresh strawberries, rich ice cream, and chilled milk.', 119, 'strawberry shake.jpg', 9),
(13, 'Dark-Chocolate shake', 'Dark Chocolate Shake is a rich, creamy, and indulgent beverage made with premium dark chocolate, chilled milk, and velvety ice cream.', 119, 'dark chocolate shake.jpg', 9),
(14, 'Oreo Lover', 'Oreo Lover Shake is a rich, creamy, and crunchy milkshake made with crushed Oreo cookies, smooth vanilla ice cream, and chilled milk.', 149, 'oreo lover shake.jpg', 9),
(15, 'Fruit Punch', 'Fruit Punch Mocktail is a vibrant and refreshing non-alcoholic beverage made with a blend of fresh fruit juices, soda, and a hint of citrus.', 149, 'moktail-fruit punch.jpg', 8),
(16, 'Litchi Limka', 'Litchi Limka Mocktail is a sweet, tangy, and fizzy non-alcoholic drink that combines the exotic flavor of litchi with the zesty freshness of Limca soda.', 159, 'moktail-litchi limka.jpg', 8),
(17, 'Strawberry mojito', 'Strawberry Mojito is a refreshing and vibrant mocktail made with fresh strawberries, mint leaves, lemon juice, and soda', 129, 'moktail-strawberry mojito.jpg', 8),
(18, 'Pineapple Pinacolada', 'Pineapple Piña Colada Mojito is a refreshing tropical mocktail that combines the creamy coconut flavor of a Piña Colada with the citrusy freshness of a classic mojito.', 120, 'Moktail Pineapple-Pinacolada.jpg', 8),
(19, 'French Fries', 'French Fries are a classic and crispy snack made from freshly cut potatoes, deep-fried to golden perfection. ', 85, 'french fries.jpg', 11),
(20, 'Masala French fries', 'Masala French Fries are a spicy twist on the classic French fries, seasoned with a flavorful blend of Indian spices. ', 90, 'masala french fries.jpg', 11),
(21, 'Garlic bread', 'Garlic Bread is a crispy, golden-brown appetizer made with fresh bread, generously coated with a rich blend of butter, garlic, and herbs', 79, 'garlic-bread.jpg', 11),
(22, 'Cheese Garlic Bread', 'Cheese Garlic Bread is a rich and flavorful appetizer made with freshly baked bread topped with a creamy garlic butter spread and melted cheese.', 99, 'cheese garlic bread.jpg', 11),
(23, 'Veg Burger', 'The Veg Burger is a delicious and wholesome fast-food delight, featuring a crispy or grilled vegetable patty layered with fresh lettuce, juicy tomatoes, onions, and creamy mayonnaise inside a soft, toasted burger bun', 79, 'veg burger.jpg', 4),
(24, 'Veg Cheese Burger', 'The Veg Cheese Burger is a mouthwatering combination of a crispy or grilled vegetable patty topped with a generous layer of melted cheese, fresh lettuce, juicy tomatoes, and onions, all packed inside a soft, toasted burger bun.', 95, 'veg cheese burger.jpg', 4),
(25, 'Maxican Burger', 'The Mexican Burger is a bold and flavorful delight, inspired by the rich and spicy flavors of Mexican cuisine. ', 89, 'maxican veg burger.jpg', 4),
(26, 'Maxican cheese burger', 'The Mexican Cheese Burger is a bold, spicy, and cheesy delight that brings the vibrant flavors of Mexico to your plate.', 99, 'mexican cheese burger.jpg', 4),
(27, 'Butter Slice', 'Butter Slice is a simple yet delicious classic, featuring freshly toasted bread generously spread with rich, creamy butter.', 35, 'butter slice.jpg', 4),
(28, 'Aloo Mutter sandwich', 'Aloo Mutter Sandwich is a delicious and satisfying snack made with a flavorful mixture of mashed potatoes (aloo) and green peas (mutter), blended with Indian spices and stuffed between slices of bread.', 119, 'aloo-matar sandwich.jpg', 4),
(29, 'Grill Aloo-mutter sandwic', 'The Grilled Aloo Mutter Sandwich is a crispy and flavorful delight, featuring a spiced mashed potato (aloo) and green peas (mutter) filling, seasoned with aromatic Indian spices and herbs. ', 129, 'grill aloo-mutter sandwich.jpg', 4),
(30, 'Veg cheese sandwich', 'The Veg Cheese Sandwich is a delicious and wholesome snack packed with fresh vegetables and melted cheese, making it a perfect choice for any time of the day', 149, 'veg cheese sandwich.jpg', 4),
(31, 'Cheese Chocolate Sandwich', 'The Cheese Chocolate Sandwich is a unique fusion of sweet and savory flavors, combining creamy melted cheese with rich, gooey chocolate. ', 139, 'cheese chocolate sandwich.jpg', 4),
(32, 'Maxican Sandwich Tortas', 'The Mexican Sandwich Tortas is a bold and flavorful Mexican-style sandwich that combines a soft, toasted telera or bolillo roll with a deliciously spiced filling.', 149, 'maxican sandwich tortas.jpg', 4),
(33, 'Veg Frankie', 'Veg Frankie is a delicious and spicy Indian street-style wrap made with a soft roti or tortilla, stuffed with a flavorful mixture of mashed potatoes, veggies, and aromatic spices.', 89, 'veg frankie.jpg', 10),
(34, 'Veg Cheese Frankie', 'The Veg Cheese Frankie is a delicious and satisfying Indian-style wrap, featuring a soft roti or tortilla filled with a spiced vegetable stuffing, melted cheese, and flavorful seasonings. ', 110, 'veg cheese frankie.jpg', 10),
(35, 'Paneer Frankie', 'The Paneer Frankie is a delicious Indian-style wrap filled with soft, marinated paneer cubes cooked in flavorful spices and wrapped in a warm, buttery roti or tortilla', 160, 'paneer frankie.jpg', 10),
(36, 'Tomato Basil Soup', 'The Tomato Basil Soup is a rich, creamy, and flavorful classic, made with fresh, ripe tomatoes and fragrant basil, slow-cooked to perfection.', 99, 'tomato basil soup.jpg', 2),
(37, 'Brooklyn Almond Soup', 'The Brooklyn Almond Soup is a rich, creamy, and nutty delight, crafted from finely blended almonds and infused with subtle spices for an indulgent yet wholesome experience', 129, 'broccoli-almond soup.jpg', 2),
(38, 'Green Salad', 'Made with a blend of fresh lettuce, cucumbers, bell peppers, and cherry tomatoes, this salad is perfect for health-conscious diners.', 55, 'green salad.jpg', 3),
(39, 'Masala Papad', 'The Masala Papad is a crispy and flavorful Indian appetizer made with deep-fried or roasted papad topped with a zesty mix of finely chopped onions, tomatoes, and fresh coriander. Sprinkled with chaat masala, black salt, and a dash of lemon juice', 95, 'masala papad.jpg', 3),
(40, 'Maxican Salad', 'The Mexican Salad is a vibrant and flavorful dish packed with fresh vegetables, protein-rich beans, and zesty Mexican spices.', 99, 'maxican salad.jpg', 3),
(41, 'Manchurian Dry', 'The Manchurian Dry is a popular Indo-Chinese appetizer featuring crispy, golden-fried vegetable balls tossed in a flavorful mix of soy sauce, chili sauce, and aromatic spices.', 169, 'manchuriyan dry.jpg', 11),
(42, 'Paneer Chilli Dry', 'The Paneer Chilli Dry is a mouthwatering Indo-Chinese appetizer made with crispy, golden-fried paneer cubes tossed in a bold and flavorful mix of soy sauce, chili sauce, and aromatic spices', 199, 'chilli-paneer-dry.jpg', 11),
(43, 'Corn Cheese Ball', 'The Corn Cheese Ball is a crispy, golden-brown delight filled with a delicious combination of sweet corn, gooey melted cheese, and flavorful seasonings.', 179, 'cheese-corn-balls.jpg', 11),
(44, 'Hakka Noodles', 'The Hakka Noodles is a popular Indo-Chinese dish featuring stir-fried noodles tossed with fresh vegetables, aromatic sauces, and Chinese seasonings for a deliciously spicy and savory flavor', 179, 'Hakka-Noodles.jpg', 12),
(45, 'Manchurian Noodles', 'The Manchurian Noodles is a delicious fusion of two classic Indo-Chinese dishes—crispy vegetable Manchurian and stir-fried noodles.', 199, 'manchuriyan noodles.jpg', 12),
(46, 'Schezwan Fried Rice', 'The Schezwan Fried Rice is a spicy and aromatic Indo-Chinese dish made with stir-fried rice tossed in fiery Schezwan sauce, crunchy vegetables, and bold Chinese seasonings. ', 149, 'schezwan fried rice.jpg', 12),
(47, 'Arrabiata Pasta', 'The Arrabiata Pasta is a classic Italian dish made with perfectly cooked pasta tossed in a rich, spicy, and tangy tomato-based Arrabiata sauce.', 249, 'Arrabiata Pasta.JPG', 13),
(48, 'Basil Pesto Pasta', 'The Basil Pesto Pasta is a rich and flavorful Italian dish made with perfectly cooked pasta tossed in a fresh and aromatic basil pesto sauce.', 259, 'basil pesto pasta.jpg', 13),
(49, 'Jain Pav Bhaji', ' The Jain Pav Bhaji is a delicious and aromatic variation of the classic Indian street food, specially prepared without onions, garlic, or potatoes, making it perfect for Jain dietary preferences.', 140, 'jain pav bhaji.jpg', 14),
(50, 'Pav Bhaji', 'Pav Bhaji is a classic Indian street food dish made with a rich and spicy mashed vegetable curry (bhaji) served with soft, butter-toasted pav', 139, 'pav bhaji.jpg', 14),
(51, 'Margherita-pizza', 'The Margherita Pizza is a timeless Italian classic, featuring a crisp and golden hand-tossed pizza base topped with rich tomato sauce, fresh mozzarella cheese, and aromatic basil leaves.', 199, 'margherita pizza.jpg', 1),
(52, 'Italian Pizza', 'The Italian Pizza is a true taste of Italy, featuring a thin, crispy crust topped with rich tomato sauce, premium mozzarella cheese, and a selection of authentic Italian herbs and fresh toppings.', 259, 'italian pizza.jpg', 1),
(53, 'Cheese Burst Pizza', 'The Cheese Burst Pizza is a dream come true for cheese lovers! This indulgent pizza features a soft, hand-tossed crust filled with a rich, gooey layer of melted cheese, making every bite irresistibly cheesy.', 269, 'cheese burst pizza.jpg', 1),
(54, 'Paneer Lababdar', 'Paneer Lababdar is a rich and flavorful North Indian curry made with soft paneer cubes cooked in a thick, creamy tomato-based gravy. ', 189, 'paneer lababdar.jpg', 15),
(55, 'Paneer Kadai', 'Paneer Kadai is a bold and flavorful North Indian dish made with soft paneer cubes cooked in a spicy and aromatic tomato-based gravy.', 209, 'paneer kadai.jpg', 15),
(56, 'Paneer Bhurji', 'Paneer Bhurji is a popular North Indian dish made with crumbled paneer sautéed in a flavorful blend of onions, tomatoes, and aromatic spices.', 209, 'Paneer-Bhurji.jpg', 15),
(57, 'Cheese Butter Masala', 'Cheese Butter Masala is a rich and indulgent North Indian curry featuring soft cheese cubes cooked in a creamy, buttery tomato-based gravy. ', 229, 'cheese butter masala.jpg', 15),
(58, 'Sahi Paneer', 'Shahi Paneer is a luxurious and mildly spiced North Indian delicacy made with soft paneer cubes cooked in a rich, creamy, and aromatic gravy. ', 249, 'sahi paneer.jpg', 15),
(59, 'Veg Kofta', 'Veg Kofta is a delicious North Indian dish featuring deep-fried vegetable dumplings (koftas) simmered in a rich and creamy tomato-based gravy.', 179, 'veg kofta.jpg', 15),
(60, 'Dal Fry', 'Dal Fry is a classic North Indian dish made with toor dal (yellow lentils) cooked to perfection and tempered with aromatic spices, garlic, onions, and tomatoes.', 249, 'dal fry.jpg', 15),
(61, 'Aloo Paratha with Raita', 'Aloo Paratha with Raita is a classic North Indian dish made with whole wheat flatbread stuffed with a spiced mashed potato filling, cooked on a griddle with ghee or butter.', 119, 'aloo-paratha.jpg', 16),
(62, 'Tawa Roti', 'Tawa Roti is a traditional Indian flatbread made from whole wheat flour, cooked on a hot tawa (griddle) until perfectly soft and slightly crisp.', 20, 'tawa roti.jpg', 16),
(63, 'Garlic Naan', 'Garlic Naan is a soft and fluffy Indian flatbread made with all-purpose flour, infused with freshly minced garlic, and cooked in a tandoor (clay oven) or on a hot griddle.', 30, 'garlic naan.jpg', 16),
(64, 'Masala Khichdi', 'Masala Khichdi is a nutritious and flavorful one-pot meal made with a perfect blend of lentils, rice, and vegetables, cooked with aromatic spices.', 179, 'masala-khichdi.jpg', 17),
(65, 'Almond Lassi', 'Almond Lassi is a rich and creamy yogurt-based Indian drink blended with almonds, cardamom, and a touch of sweetness. ', 89, 'almond lassi.jpg', 18),
(66, 'Masala Butter Milk', 'Masala Buttermilk is a refreshing and lightly spiced yogurt-based drink, perfect for digestion and hydration', 30, 'masala butter milk.jpg', 18),
(67, 'Coke', 'Coke is a world-famous, refreshing carbonated soft drink with a bold and crisp cola flavor', 50, 'coke.jpg', 19);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_staff`
--

CREATE TABLE `tbl_staff` (
  `staff_id` int(11) NOT NULL,
  `staff_name` varchar(15) NOT NULL,
  `job_title` char(10) NOT NULL,
  `join_date` varchar(15) NOT NULL,
  `staff_password` int(10) NOT NULL,
  `staff_gender` char(6) NOT NULL,
  `staff_email` varchar(20) NOT NULL,
  `staff_phone` int(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_staff`
--

INSERT INTO `tbl_staff` (`staff_id`, `staff_name`, `job_title`, `join_date`, `staff_password`, `staff_gender`, `staff_email`, `staff_phone`) VALUES
(1, 'Pooja Suthar', 'Chef', '2022-06-25', 81288, 'Female', 'pooja023@gmail.com', 1927328291),
(2, 'Rahul Jain', 'Waiter', '2023-09-02', 123456, 'Male', 'rahul234@gmail.com', 2147483647),
(3, 'Manish Bhavsar', 'Manager', '2022-07-23', 98765, 'Male', 'manish987@gmail.com', 1234562822),
(4, 'Bhavy Patel', 'Delivery P', '2022-09-23', 998877, 'Male', 'bhavya098@gmail.com', 1129324422),
(5, 'Krishna Barot', 'Chef', '2024-06-25', 66537, 'Male', 'krishna@gmail.com', 2147483647),
(6, 'Manish Bhuva', 'Delivery P', '14-12-2024', 12345, 'Male', 'manish99@gmail.com', 2134532454);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_subcategory`
--

CREATE TABLE `tbl_subcategory` (
  `subcategory_id` int(11) NOT NULL,
  `subcategory_name` varchar(25) NOT NULL,
  `category_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_subcategory`
--

INSERT INTO `tbl_subcategory` (`subcategory_id`, `subcategory_name`, `category_id`) VALUES
(1, 'Pizza', 2),
(2, 'Soup', 1),
(3, 'Salad / Papad', 5),
(4, 'Snaks', 1),
(5, 'Fruit juice', 4),
(6, 'Tea', 1),
(7, 'Coffee', 1),
(8, 'Mocktail', 1),
(9, 'Shake', 1),
(10, 'Frenkie', 5),
(11, 'Starter', 1),
(12, 'Chinese', 2),
(13, 'Italian', 2),
(14, 'Pav-bhaji', 2),
(15, 'Panjabi Food', 2),
(16, 'Tandoor / Tawa', 2),
(17, 'Biriyani / Khichdi', 2),
(18, 'Lassi / Buttermilk', 4),
(19, 'Cold-drinks', 4),
(20, 'Ice-cream', 3);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_tabel`
--

CREATE TABLE `tbl_tabel` (
  `table_id` int(11) NOT NULL,
  `capacity` int(3) NOT NULL,
  `status` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_tabel`
--

INSERT INTO `tbl_tabel` (`table_id`, `capacity`, `status`) VALUES
(1, 4, 'Available'),
(2, 2, 'Reserved'),
(3, 6, 'Available'),
(4, 4, 'Reserved'),
(5, 6, 'Reserved');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_tabelbooking`
--

CREATE TABLE `tbl_tabelbooking` (
  `tbooking_id` int(11) NOT NULL,
  `tbooking_date` varchar(15) NOT NULL,
  `tbooking_time` time NOT NULL,
  `num_of_guest` int(11) NOT NULL,
  `tbooking_status` varchar(20) NOT NULL,
  `cust_id` int(11) NOT NULL,
  `table_id` int(11) NOT NULL,
  `personal_request` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_tabelbooking`
--

INSERT INTO `tbl_tabelbooking` (`tbooking_id`, `tbooking_date`, `tbooking_time`, `num_of_guest`, `tbooking_status`, `cust_id`, `table_id`, `personal_request`) VALUES
(1, '2025-01-01', '12:30:00', 4, 'cancel', 1, 1, ''),
(2, '2025-01-03', '10:00:00', 2, 'Pending', 2, 2, ''),
(3, '2025-01-05', '14:30:00', 6, 'Confirmed', 3, 3, ''),
(4, '2025-01-16', '19:30:00', 4, 'Confirmed', 4, 4, ''),
(5, '2025-01-20', '20:30:00', 5, 'Confirmed', 5, 5, ''),
(9, '2025-02-24', '13:16:00', 4, 'Pending', 6, 0, ''),
(10, '2025-03-24', '02:00:00', 20, 'Pending', 1, 0, '2');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tbl_admin`
--
ALTER TABLE `tbl_admin`
  ADD PRIMARY KEY (`admin_id`);

--
-- Indexes for table `tbl_area`
--
ALTER TABLE `tbl_area`
  ADD PRIMARY KEY (`area_id`);

--
-- Indexes for table `tbl_cart`
--
ALTER TABLE `tbl_cart`
  ADD PRIMARY KEY (`cart_id`);

--
-- Indexes for table `tbl_categories`
--
ALTER TABLE `tbl_categories`
  ADD PRIMARY KEY (`category_id`);

--
-- Indexes for table `tbl_customer`
--
ALTER TABLE `tbl_customer`
  ADD PRIMARY KEY (`cust_id`);

--
-- Indexes for table `tbl_custpackage`
--
ALTER TABLE `tbl_custpackage`
  ADD PRIMARY KEY (`custpack_id`);

--
-- Indexes for table `tbl_delivery`
--
ALTER TABLE `tbl_delivery`
  ADD PRIMARY KEY (`delivery_id`);

--
-- Indexes for table `tbl_event`
--
ALTER TABLE `tbl_event`
  ADD PRIMARY KEY (`event_id`);

--
-- Indexes for table `tbl_feedback`
--
ALTER TABLE `tbl_feedback`
  ADD PRIMARY KEY (`feedback_id`);

--
-- Indexes for table `tbl_hall`
--
ALTER TABLE `tbl_hall`
  ADD PRIMARY KEY (`hall_id`);

--
-- Indexes for table `tbl_hallbooking`
--
ALTER TABLE `tbl_hallbooking`
  ADD PRIMARY KEY (`hbooking_id`);

--
-- Indexes for table `tbl_invoice`
--
ALTER TABLE `tbl_invoice`
  ADD PRIMARY KEY (`invoice_id`);

--
-- Indexes for table `tbl_menu`
--
ALTER TABLE `tbl_menu`
  ADD PRIMARY KEY (`menu_id`);

--
-- Indexes for table `tbl_order`
--
ALTER TABLE `tbl_order`
  ADD PRIMARY KEY (`order_id`);

--
-- Indexes for table `tbl_order_item`
--
ALTER TABLE `tbl_order_item`
  ADD PRIMARY KEY (`orderitem_id`);

--
-- Indexes for table `tbl_packge`
--
ALTER TABLE `tbl_packge`
  ADD PRIMARY KEY (`package_id`);

--
-- Indexes for table `tbl_payment`
--
ALTER TABLE `tbl_payment`
  ADD PRIMARY KEY (`payment_id`);

--
-- Indexes for table `tbl_product`
--
ALTER TABLE `tbl_product`
  ADD PRIMARY KEY (`product_id`);

--
-- Indexes for table `tbl_staff`
--
ALTER TABLE `tbl_staff`
  ADD PRIMARY KEY (`staff_id`);

--
-- Indexes for table `tbl_subcategory`
--
ALTER TABLE `tbl_subcategory`
  ADD PRIMARY KEY (`subcategory_id`);

--
-- Indexes for table `tbl_tabel`
--
ALTER TABLE `tbl_tabel`
  ADD PRIMARY KEY (`table_id`);

--
-- Indexes for table `tbl_tabelbooking`
--
ALTER TABLE `tbl_tabelbooking`
  ADD PRIMARY KEY (`tbooking_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `tbl_admin`
--
ALTER TABLE `tbl_admin`
  MODIFY `admin_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `tbl_area`
--
ALTER TABLE `tbl_area`
  MODIFY `area_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tbl_cart`
--
ALTER TABLE `tbl_cart`
  MODIFY `cart_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `tbl_categories`
--
ALTER TABLE `tbl_categories`
  MODIFY `category_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tbl_customer`
--
ALTER TABLE `tbl_customer`
  MODIFY `cust_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `tbl_custpackage`
--
ALTER TABLE `tbl_custpackage`
  MODIFY `custpack_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `tbl_delivery`
--
ALTER TABLE `tbl_delivery`
  MODIFY `delivery_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `tbl_event`
--
ALTER TABLE `tbl_event`
  MODIFY `event_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `tbl_feedback`
--
ALTER TABLE `tbl_feedback`
  MODIFY `feedback_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `tbl_hall`
--
ALTER TABLE `tbl_hall`
  MODIFY `hall_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tbl_hallbooking`
--
ALTER TABLE `tbl_hallbooking`
  MODIFY `hbooking_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `tbl_invoice`
--
ALTER TABLE `tbl_invoice`
  MODIFY `invoice_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `tbl_menu`
--
ALTER TABLE `tbl_menu`
  MODIFY `menu_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tbl_order`
--
ALTER TABLE `tbl_order`
  MODIFY `order_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `tbl_order_item`
--
ALTER TABLE `tbl_order_item`
  MODIFY `orderitem_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `tbl_packge`
--
ALTER TABLE `tbl_packge`
  MODIFY `package_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `tbl_payment`
--
ALTER TABLE `tbl_payment`
  MODIFY `payment_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tbl_product`
--
ALTER TABLE `tbl_product`
  MODIFY `product_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=71;

--
-- AUTO_INCREMENT for table `tbl_staff`
--
ALTER TABLE `tbl_staff`
  MODIFY `staff_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `tbl_subcategory`
--
ALTER TABLE `tbl_subcategory`
  MODIFY `subcategory_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `tbl_tabel`
--
ALTER TABLE `tbl_tabel`
  MODIFY `table_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tbl_tabelbooking`
--
ALTER TABLE `tbl_tabelbooking`
  MODIFY `tbooking_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
