/*
 Navicat Premium Dump SQL

 Source Server         : localhost3306
 Source Server Type    : MySQL
 Source Server Version : 80404 (8.4.4)
 Source Host           : localhost:3306
 Source Schema         : task_db

 Target Server Type    : MySQL
 Target Server Version : 80404 (8.4.4)
 File Encoding         : 65001

 Date: 06/06/2026 08:37:42
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for tag
-- ----------------------------
DROP TABLE IF EXISTS `tag`;
CREATE TABLE `tag`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `user_id` bigint NOT NULL,
  `create_time` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `tag_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tag
-- ----------------------------
INSERT INTO `tag` VALUES (1, '专业课学习', 1, '2026-06-03 09:42:21');
INSERT INTO `tag` VALUES (2, '毕业设计', 1, '2026-06-03 09:42:21');
INSERT INTO `tag` VALUES (3, '日常起居', 1, '2026-06-03 09:42:21');
INSERT INTO `tag` VALUES (4, '社团与竞赛', 1, '2026-06-03 09:42:21');

-- ----------------------------
-- Table structure for task
-- ----------------------------
DROP TABLE IF EXISTS `task`;
CREATE TABLE `task`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `title` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '任务标题',
  `description` text CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '任务描述',
  `status` varchar(20) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT '待办' COMMENT '状态：待办/进行中/已完成',
  `create_time` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
  `user_id` bigint NULL DEFAULT NULL COMMENT '用户ID',
  `tag_id` bigint NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `fk_task_user`(`user_id` ASC) USING BTREE,
  INDEX `tag_id`(`tag_id` ASC) USING BTREE,
  CONSTRAINT `fk_task_user` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `task_ibfk_1` FOREIGN KEY (`tag_id`) REFERENCES `tag` (`id`) ON DELETE SET NULL ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 11 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '任务表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of task
-- ----------------------------
INSERT INTO `task` VALUES (1, '整理数据结构期末复习笔记', '整理二叉树、红黑树以及图的遍历核心算法代码，准备下周的期末模拟考。', '待办', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 1);
INSERT INTO `task` VALUES (2, '完成计算机网络课程设计报告', '撰写基于 Socket 的局域网即时聊天程序设计报告，并打包源码提交给学习委员。', '已完成', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 1);
INSERT INTO `task` VALUES (3, '毕设中期答辩 PPT 制作与润色', '准备 10-15 页的毕设进展幻灯片，重点突出系统架构设计图和已完成的数据库表结构描述。', '待办', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 2);
INSERT INTO `task` VALUES (4, '毕设论文第一章绪论撰写', '查阅国内外相关文献，完成关于任务清单管理系统发展现状与研究意义的 2000 字撰写。', '已完成', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 2);
INSERT INTO `task` VALUES (5, '去学校图书馆归还过期图书', '把上个月借阅的《深入理解计算机系统》和《MySQL 必知必会》带去一楼服务台归还，避免进一步超期扣分。', '待办', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 3);
INSERT INTO `task` VALUES (6, '寝室大扫除与个人书桌整理', '清理寝室阳台杂物，擦洗窗户，并将个人电脑桌上的书籍重新分类收纳，营造舒适的学习环境。', '已完成', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 3);
INSERT INTO `task` VALUES (7, '参加第十四届软件创新大赛线上宣讲会', '今晚 19:30 准时通过腾讯会议进入线上会议室，听取大赛赛制讲解及历届优秀获奖案例分析。', '待办', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 4);
INSERT INTO `task` VALUES (8, '提交美赛数学建模比赛报名表', '与队友确认好个人信息后，将 PDF 格式的确认表发给指导老师进行盖章备案。', '已完成', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 4);
INSERT INTO `task` VALUES (9, '复习考研/公考英语核心词汇 100 个', '使用单词软件完成今日份的单词背诵，并手写摘录 10 个高频阅读句型。', '待办', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 1);
INSERT INTO `task` VALUES (10, '预约下午 3 点的学校心理健康讲座', '在学校易班平台上提交预约申请，讲座主题为‘如何在高压期末周进行自我情绪调节’。', '已完成', '2026-06-03 09:42:20', '2026-06-03 09:42:20', 1, 3);

-- ----------------------------
-- Table structure for user
-- ----------------------------
DROP TABLE IF EXISTS `user`;
CREATE TABLE `user`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `username` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '用户名',
  `password` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '密码',
  `create_time` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '用户表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of user
-- ----------------------------
INSERT INTO `user` VALUES (1, 'liuxuyang', '123456', '2026-06-03 09:42:21', '2026-06-03 09:42:21');

SET FOREIGN_KEY_CHECKS = 1;
