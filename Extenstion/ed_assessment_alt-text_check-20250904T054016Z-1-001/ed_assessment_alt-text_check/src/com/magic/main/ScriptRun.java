package com.magic.main;

import java.io.IOException;



import java.text.SimpleDateFormat;
import java.time.Duration;
import java.time.Instant;
import java.util.ArrayList;
import java.util.Date;
import java.util.Scanner;

import org.apache.log4j.LogManager;
import org.apache.log4j.Logger;
import org.apache.log4j.xml.DOMConfigurator;
import org.openqa.selenium.WebDriver;

import com.magic.ed.EdLoginPage;
import com.magic.ed.EdPage;
import com.magic.utils.ExcelUtils;
import com.magic.utils.SeleniumUtil;
import com.magic.utils.WebDriverFactory;

/**
 * @author harshit.rai
 *
 */

public class ScriptRun implements Constants {
	
	static {
		SimpleDateFormat dateFormat = new SimpleDateFormat("yyyy-MM-dd_hh-mm-ss");
		System.setProperty("current.date", dateFormat.format(new Date()));
		DOMConfigurator.configure("log4j.xml");
	}
	
	private static final Logger logger = LogManager.getLogger(ScriptRun.class);

	private WebDriver driver;
	private ArrayList<String> guidList=new ArrayList<String>();

	public static void main(String[] args) {
		ScriptRun main = new ScriptRun();
		Instant startTime = SeleniumUtil.getTime();
		try {
			main.start();
		} catch (Exception e) {
			logger.error("Exception at main",e);
			e.printStackTrace();
		} finally {
			Instant endTime = SeleniumUtil.getTime();
			Duration timeTaken = SeleniumUtil.getTimeDifference(startTime, endTime);
			logger.info("Total time taken in execution : " + timeTaken.getSeconds() / 60);
		}
	}

	private void start() throws InterruptedException, IOException {
		readInputFile(INPUT_FOLDER, INPUT_FILENAME, SHEETNAME);
		driver=WebDriverFactory.getWebDriver();
		driver.get(URL);
		EdPage edPage=new EdPage(driver);
		EdOperation edOperation= new EdOperation(driver);
		EdLoginPage.getHomePage(driver,USERNAME,PASSWORD);
		//edPage.selectGrade(GRADE);
		waitToPressEnter();
		edOperation.startSerachOperationForGrade(GRADE,guidList);
		//driver.quit();
	}
	

	private void readInputFile(String folderName, String filename, String sheetName) throws IOException, InterruptedException {
		int rowCount = ExcelUtils.getRowCount(folderName, filename, sheetName);
		logger.info("Row Count : "+rowCount);
		String referenceActivity = "";
		ExcelUtils.getExcelFile(folderName, filename);
		ExcelUtils.getSheet(sheetName);
		for (int rowNum = 1; rowNum <= rowCount; rowNum++) {
			referenceActivity = ExcelUtils.readExcel(rowNum, COL_A);
			guidList.add(referenceActivity);
			logger.info(rowNum + " ReferenceActivity : " + referenceActivity);
		}
		ExcelUtils.closeExcelFile(folderName, filename);
	}
	
	public static void waitToPressEnter() {
		System.out.println(" Press Enter to start the script");
		new Scanner(System.in).nextLine();
		System.out.println("Loading............");
	}
}
