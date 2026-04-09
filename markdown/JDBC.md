---
title: "JDBC"
date: 2026-04-06 19:58:26
---


# JDBC


## 英文：Java Database Connectivity


## 解释：Java语言访问关系型数据库的标准接口


## MVC架构：model-.view-controller

  - 
![07becc47](images/07becc47_67c1e588.png)


## 项目中导入mysq驱动包

  - 
![c205eb62](images/c205eb62_66067908.png)

    - 
![5d22131a](images/5d22131a_7ce40243.png)

      - 
![b58e0f9e](images/b58e0f9e_f99a508a.png)

  - **将驱动包沾到lib目录下**
  - 
![7144377b](images/7144377b_eeaa774d.png)

    - **添加为库**
    - 
![fcbca6fb](images/fcbca6fb_21873f72.png)


## JDBC五大步骤

  - **1加载驱动**
    - **Class.forName("com.mysql.cj.jdbc.Driver");**
  - **2获得连接，实现连接数据库**
    - **Connection connection=
DriverManager.getConnection("jdbc:mysql://localhost:3306/yjx","root","password");**
      - **jdbc连接方式，mysql数据库类型localhost本机，3306端口，yjx数据库名称，账号，密码**
  - **3声明语句对象**
    - **Statement statement=connection.createStatement();**
      - **直接使用+号静态连接，安全性低**
    - **prepareStatement=connection.prepareStatement("delete from dept where dept_id=?");**
      - **为占位符赋值，注意：从1开始**
  - **4执行sgl语句**
    - **int rows =prepareStatement.executeUpdate();**
      - **删改使用executeUpdate();**
      - **查询使用executeQuery();返回结果集ResultSet**
  - **5关闭资源**
    - **try{
if(preparedStatement!=null){
preparedStatement.close();
if(connection!=null){
connection.close();
}catch(SQLException e){
throw new RuntimeException(e);}**
      - **原则：先开后关**

## idea添加数据源

  - 
![62a057ce](images/62a057ce_ca987c4b.png)

    - 
![3aa93a5a](images/3aa93a5a_e7dba766.png)

      - 
![a99b634d](images/a99b634d_de1dbca7.png)

        - 
![1cf0148a](images/1cf0148a_7fb5c871.png)

  - 
![1e12ce64](images/1e12ce64_5d3884b2.png)


## 实现

  - **增删改示例**
    - **public boolean deleteDept(int deptld){
Connection connection null;
PreparedStatement preparedStatement
null;
try
Class.forName("com.mysql.cjjdbc.Driver");
connection
DriverManager.getConnection("jdbc:mysql://loc
alhost:3306/yix_dbl","root","root");
preparedStatement
connection.prepareStatement("delete from
dept where dept_id ?")
preparedStatement.setint(1,deptld);
int rows
preparedStatement.executeUpdate();
if(rows>0){
return true;
}
catch(ClassNotFoundException e){
throw new RuntimeException(e);
catch (SQLException e){
throw new RuntimeException(e);
}finally
try{
if(preparedStatement!=null){
preparedStatement.close();
if(connection!=null){
connection.close();
}catch(SQLException e){
throw new RuntimeException(e);
}
return false;**
      - **public boolean updateDept(Dept dept){
Connection connection null;
PreparedStatement preparedStatement
null;
try
Class.forName("com.mysql.cjjdbc.Driver");
connection
DriverManager.getConnection("jdbc:mysql://Loc
alhost:3306/yix_dbl","root","root");
preparedStatement
connection.prepareStatement("update dept set
dept_name=?,location_id=?where dept_id=?");
preparedStatement.setString(1,dept.getDeptNa
me());
preparedStatement.setInt(2,dept.getLocationld()
)
preparedStatement.setlnt(3,dept.getDeptld());
int rows
preparedStatement.executeUpdate();
if(rows>0){
return true;
}
catch(ClassNotFoundException e){
throw new RuntimeException(e);
catch (SQLException e){
throw new RuntimeException(e);
}finally
try{
if(preparedStatement!=null){
preparedStatement.close();
if(connection!=null){
connection.close();
}
}catch(SQLException e){
throw new RuntimeException(e);
}
}
return false;**
    - **public boolean addDept(Dept dept){
Connection connection null;
PreparedStatement preparedStatement
null;
try
Class.forName("com.mysql.cj.jdbc.Driver");
connection
DriverManager.getConnection("jdbc:mysql://loc
alhost:3306/yix_db1","root","root");
preparedStatement
connection.prepareStatement("insert into dept
values (null,?,?)");
preparedStatement.setString(1,dept.getDeptNa
me();
preparedStatement.setInt(2,dept.getLocationld()
int rows
preparedStatement.executeUpdate();
if(rows>0){
return true;
}
catch(ClassNotFoundException e){
throw new RuntimeException(e);
catch (SQLException e){
throw new RuntimeException(e);
}finally
try{
if(preparedStatement!=null){
preparedStatement.close();
if(connection!=null){
connection.close();
}catch(SQLException e){
throw new RuntimeException(e);
}
turn false;**
  - **查询**
    - **ResultSet结果集**
      - **next()指向下一行，有为true，无数据则返回false**
      - **getXXX(x)方法实现获得信息，参数可以是下标也可以是列名**
    - **代码**
      - **public List<Dept>selectAllDepts(){
Connection connection null;
PreparedStatement preparedStatement
null;
ResultSet resultSet null;
List<Dept>deptList new ArrayList<>();
try
Class.forName("com.mysql.cj.jdbc.Driver");
connection
DriverManager.getConnection("jdbc:mysql://loc
alhost:3306/yix_dbl","root","root");
preparedStatement
connection.prepareStatement("select from
dept");
resultSet
preparedStatement.executeQuery();//executeQ
uery执行查询功能，返回结果集ResultSet
while(resultSet.next()){
Dept dept new Dept();
dept.setDeptld(resultSet.getint(1));//dept.setDep
tld(resultSet.getInt("dept_id"));
dept.setDeptName(resultSet.getString("dept_na
me"):
dept.setLocationld(resultSet.getInt("location_id"
deptList.add(dept);
catch(ClassNotFoundException e){
throw new RuntimeException(e);
catch (SQLException e){
throw new RuntimeException(e);
}finally
try{
if(resultSet!=null){
resultSet.close();
3
if(preparedStatement!=null){
preparedStatement.close();
if(connection!=null){
connection.close(;
}catch(SQLException e){
throw new RuntimeException(e);
}
return deptList;**
        - **public Dept selectDeptByld(int deptld){
Connection connection null;
PreparedStatement preparedStatement
null;
ResultSet resultSet null;
try
Class.forName("com.mysql.cj.jdbc.Driver");
connection
DriverManager.getConnection("jdbc:mysql://Loc
alhost:3306/yix_dbl","root","root");
preparedStatement
connection.prepareStatement("select from
dept where dept_id ?")
preparedStatement.setInt(1,deptld);
resultSet
preparedStatement.executeQuery();//executeQ
uery执行查询功能，返回结果集ResultSet
if(resultSet.next()){
Dept dept new Dept();
dept.setDeptld(resultSet.getInt(1));//dept.setDep
tld(resultSet.getint("dept_id"));
dept.setDeptName(resultSet.getString("dept_na
me"):
dept.setLocationld(resultSet.getInt("location_id"
):
return dept;
catch (ClassNotFoundException e){
throw new RuntimeException(e);
catch(SQLException e){
throw new RuntimeException(e);
}finally
try{
if(resultSet!=null){
resultSet.close();
if(preparedStatement!=null){
preparedStatement.close();
if(connection!=null){
connection.close();
}catch(SQLException e){
throw new RuntimeException(e);
}
return null;**

## 封装工具类

  - **public class DbUtils
private static final String URL
"jdbc:mysql://localhost:3306/yix_db1";
private static final String USER "root";
private static final String PASSWORD ="root";
private static final String DRIVER
'com.mysql.cjjdbc.Driver";
/静态加载驱动程序
static
try{
Class.forName(DRIVER);
catch(ClassNotFoundException e){
e.printStackTrace();
}
/获得连接对象
public static Connection getConnection(){
Connection connection null;
try{
connection
DriverManager.getConnection(URL,USER,
PASSWORD);
catch(SQLException e){
e.printStackTrace();
return connection;
public static void close(Connection
connection,PreparedStatement
preparedStatement,ResultSet resultSet){
try{
if(resultSet!=null){
resultSet.close();
if(preparedStatement!=null){
preparedStatement.close();
}
if(connection!=null){
connection.close0;
}catch(SQLException e){
e.printStackTrace();
}
public static void close(Connection
connection,PreparedStatement
preparedStatement){
try{
if(preparedStatement!=null){
preparedStatement.close();
if(connection!=null){
connection.close();
}catch(SQLException e){
e.printStackTrace();
}**
  - **实现调用**
    - **public boolean deleteDept(int deptld){
Connection connection null;
PreparedStatement preparedStatement
null;
try
connection DbUtils.getConnection();
preparedStatement
connection.prepareStatement("delete from
dept where dept_id ?")
preparedStatement.setint(1,deptld);
int rows
preparedStatement.executeUpdate();
if(rows>0){
return true;
}
catch(SQLException e){
throw new RuntimeException(e);
}finally
DbUtils.close(connection,preparedStatement);
return false;**

## 补充，不定长参数方法

  - **思考完成：可不可以利用它？完成DbUtils的优化**
  - **格式 类型_参数名**
  - 
![1ea96120](images/1ea96120_b683302a.png)


## mysql补充：函数和存储过程

  - **提高代码复用性：频繁重复写的SQL逻辑，封装成函数/存储过程，一次创建，多处调用**
  - 
![34133400](images/34133400_097f86c6.png)

  - 
![8e1d2a4e](images/8e1d2a4e_bd9037ec.png)

    - 
![86a31104](images/86a31104_47d768ae.png)

      - 
![53e3aaab](images/53e3aaab_175c1425.png)

  - 
![22c29af8](images/22c29af8_654e4a4e.png)

  - **函数定义**
    - **根据id查询名字**
    - 
![d56f2d06](images/d56f2d06_2878a508.png)

    - **调用**
      - 
![2556c8e6](images/2556c8e6_43d1c219.png)

  - **存储过程**
    - 
![80e4450e](images/80e4450e_25a9e2a8.png)

      - 
![329b196b](images/329b196b_c6a8bccf.png)

    - **需求根据部门id查询该部门的员工**
    - 
![bfdd8b41](images/bfdd8b41_ee8b928f.png)

      - **调用**
      - 
![4b9d2a65](images/4b9d2a65_5f788eb2.png)
