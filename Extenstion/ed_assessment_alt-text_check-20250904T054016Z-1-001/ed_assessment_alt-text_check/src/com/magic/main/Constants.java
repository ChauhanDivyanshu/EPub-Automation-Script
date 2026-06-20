/**
 * 
 */
package com.magic.main;

import java.util.Date;

import com.magic.utils.EnvironmentPropertiesReader;

/**
 * @author taushif.ahmad
 *
 */
public interface Constants {
	
	EnvironmentPropertiesReader prop=EnvironmentPropertiesReader.getInstance();
	String URL=prop.getProperty("url").trim();
	String STATE=prop.getProperty("State").trim();
	String DISTRICT=prop.getProperty("District").trim();
	String USERNAME=prop.getProperty("Username").trim();
	String PASSWORD=prop.getProperty("Password").trim();
	String GRADE=prop.getProperty("Grade").trim();
	String INPUT_FILENAME=prop.getProperty("Input_ExcelFile").trim();
	String SHEETNAME=prop.getProperty("SheetName").trim();
	
	String INPUT_FOLDER="resources";
	
	String REPORT_FOLDER="report";
	String REPORT_FILENAME="Alt-text Report";
	String REPORT_SHEET1="Sheet1";
	String REPORT_FILE_TEST_ATTEMPT_AT_STUDENT="Report_Tooltip_Check";
	
	int COL_A=0;
	int COL_B=1;
	int COL_C=2;
	int COL_D=3;
	int COL_E=4;
	int COL_F=5;
	int COL_G=6;
}

	

