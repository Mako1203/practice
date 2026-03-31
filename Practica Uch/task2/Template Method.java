public abstract class AbstractReportGenerator<T> {

    protected Database db;
    protected ReportFormatter formatter;
    protected ReportHandler handler;

    public String generate(Date from, Date to) {

        StringBuilder sb = new StringBuilder();

        appendHeader(sb);
        appendPeriod(sb, from, to);

        List<T> data = fetchData(from, to);

        if (data.isEmpty()) {
            sb.append("No data");
            return sb.toString();
        }

        buildBody(sb, data);

        String report = formatter.format(sb.toString());

        handler.handle(report);

        return report;
    }

    protected void appendHeader(StringBuilder sb) {
        sb.append("=== REPORT ===\n");
    }

    protected void appendPeriod(StringBuilder sb, Date from, Date to) {
        sb.append("Period: ").append(from).append(" - ").append(to).append("\n");
    }

    protected abstract List<T> fetchData(Date from, Date to);

    protected abstract void buildBody(StringBuilder sb, List<T> data);
}