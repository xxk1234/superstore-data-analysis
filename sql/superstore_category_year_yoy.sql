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
-- Table structure for table `category_year_yoy`
--

DROP TABLE IF EXISTS `category_year_yoy`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `category_year_yoy` (
  `year` int DEFAULT NULL,
  `category` text COLLATE utf8mb4_unicode_ci,
  `cat_sales` double DEFAULT NULL,
  `cat_profit` double DEFAULT NULL,
  `cat_margin` double DEFAULT NULL,
  `cat_sales_yoy` double DEFAULT NULL,
  `cat_profit_yoy` double DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `category_year_yoy`
--

LOCK TABLES `category_year_yoy` WRITE;
/*!40000 ALTER TABLE `category_year_yoy` DISABLE KEYS */;
INSERT INTO `category_year_yoy` VALUES (2011,'Furniture',756171,53696.926400000004,7.1,NULL,NULL),(2011,'Office Supplies',675642,85996.5343,12.73,NULL,NULL),(2011,'Technology',827698,109247.35084,13.2,NULL,NULL),(2012,'Furniture',858913,58132.834,6.77,13.59,8.26),(2012,'Office Supplies',795113,103305.50779999999,12.99,17.68,20.13),(2012,'Technology',1023467,145976.9373,14.26,23.65,33.62),(2013,'Furniture',1117739,85640.4305,7.66,30.13,47.32),(2013,'Office Supplies',1010793,149245.7358,14.77,27.13,44.47),(2013,'Technology',1277328,173626.59388,13.59,24.8,18.94),(2014,'Furniture',1378061,89312.0629,6.48,23.29,4.29),(2014,'Office Supplies',1305782,179926.0564,13.78,29.18,20.56),(2014,'Technology',1616198,234927.85116,14.54,26.53,35.31);
/*!40000 ALTER TABLE `category_year_yoy` ENABLE KEYS */;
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
