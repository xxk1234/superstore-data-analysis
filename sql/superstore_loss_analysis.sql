-- MySQL dump 10.13  Distrib 8.0.45, for Win64 (x86_64)
--
-- Host: localhost    Database: superstore
-- ------------------------------------------------------
-- Server version	8.0.45

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `loss_analysis`
--

DROP TABLE IF EXISTS `loss_analysis`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `loss_analysis` (
  `category` text COLLATE utf8mb4_unicode_ci,
  `sub_category` text COLLATE utf8mb4_unicode_ci,
  `discount_range` text COLLATE utf8mb4_unicode_ci,
  `region` text COLLATE utf8mb4_unicode_ci,
  `order_count` bigint DEFAULT NULL,
  `loss_rate_pct` double DEFAULT NULL,
  `avg_profit` double DEFAULT NULL,
  `total_profit` double DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `loss_analysis`
--

LOCK TABLES `loss_analysis` WRITE;
/*!40000 ALTER TABLE `loss_analysis` DISABLE KEYS */;
INSERT INTO `loss_analysis` VALUES ('Office Supplies','Paper','40%以上','North',21,100,-16.71,-350.85),('Office Supplies','Envelopes','40%以上','South',35,100,-32.42,-1134.83),('Office Supplies','Art','40%以上','North',77,100,-24.77,-1907.67),('Office Supplies','Art','40%以上','Central',83,100,-29.77,-2471.28),('Furniture','Bookcases','40%以上','Central',39,100,-300.24,-11709.2),('Furniture','Furnishings','40%以上','Central',144,100,-42.4,-6105.83),('Office Supplies','Binders','40%以上','Africa',146,100,-17.65,-2576.2),('Furniture','Bookcases','40%以上','EMEA',76,100,-173.42,-13180.1),('Office Supplies','Storage','40%以上','Africa',111,100,-76.53,-8494.67),('Office Supplies','Art','40%以上','Africa',144,100,-32.78,-4720.08),('Office Supplies','Labels','40%以上','Africa',40,100,-8.55,-341.83),('Office Supplies','Supplies','40%以上','Africa',53,100,-36.94,-1958.06),('Office Supplies','Fasteners','40%以上','Africa',55,100,-12.04,-661.98),('Office Supplies','Paper','40%以上','Central',31,100,-21.81,-676.24),('Office Supplies','Storage','40%以上','EMEA',210,100,-73.58,-15451.37),('Office Supplies','Supplies','40%以上','EMEA',61,100,-31.07,-1895.35),('Office Supplies','Art','40%以上','EMEA',245,100,-25.83,-6327.19),('Office Supplies','Binders','40%以上','East',171,100,-34.92,-5971.64),('Furniture','Bookcases','40%以上','East',18,100,-236.43,-4255.81),('Furniture','Chairs','40%以上','Africa',45,100,-211.45,-9515.23),('Furniture','Bookcases','40%以上','West',15,100,-259.66,-3894.94),('Office Supplies','Paper','40%以上','Africa',46,100,-31.9,-1467.54),('Office Supplies','Binders','40%以上','West',77,100,-28.9,-2224.98),('Office Supplies','Binders','40%以上','South',207,100,-47.8,-9894.7),('Furniture','Furnishings','40%以上','EMEA',75,100,-52.18,-3913.52),('Furniture','Chairs','40%以上','South',84,100,-136.17,-11438.58),('Office Supplies','Fasteners','40%以上','EMEA',74,100,-8.93,-660.63),('Technology','Machines','40%以上','Africa',49,100,-163.64,-8018.2),('Furniture','Chairs','40%以上','EMEA',82,100,-173.34,-14213.49),('Office Supplies','Appliances','40%以上','EMEA',52,100,-223.19,-11606.11);
/*!40000 ALTER TABLE `loss_analysis` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-15 13:18:07
